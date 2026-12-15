import Foundation
import WebKit

/// Serves the bundled web build (the app bundle's `web` folder) at `studio://app/`.
///
/// A file: URL can't load the app: WebAssembly, module scripts and workers need real responses
/// with media types, and one stable origin keeps the saved designs between launches.
final class BundleSchemeHandler: NSObject, WKURLSchemeHandler {
    static let scheme = "studio"
    static let host = "app"
    static let startURL = URL(string: "\(scheme)://\(host)/index.html")

    private let root: URL?
    /// Tasks WebKit has started and not stopped. Main thread only.
    private var live = Set<ObjectIdentifier>()
    private let files = DispatchQueue(label: "studio.bundle-files", qos: .userInitiated)

    override init() {
        root = Bundle.main.resourceURL?.appendingPathComponent("web", isDirectory: true).standardizedFileURL
        super.init()
    }

    func webView(_ webView: WKWebView, start task: WKURLSchemeTask) {
        let id = ObjectIdentifier(task)
        live.insert(id)
        guard let url = task.request.url, let file = fileURL(for: url) else {
            finish(task, id: id, url: task.request.url, status: 404, type: "text/plain", body: Data())
            return
        }
        let type = Self.mediaType(forExtension: file.pathExtension)
        files.async {
            let body = try? Data(contentsOf: file, options: .mappedIfSafe)
            DispatchQueue.main.async {
                if let body {
                    self.finish(task, id: id, url: url, status: 200, type: type, body: body)
                } else {
                    self.finish(task, id: id, url: url, status: 404, type: "text/plain", body: Data())
                }
            }
        }
    }

    func webView(_ webView: WKWebView, stop task: WKURLSchemeTask) {
        live.remove(ObjectIdentifier(task))
    }

    /// Answers a task, unless WebKit stopped it meanwhile (answering a stopped task raises).
    private func finish(_ task: WKURLSchemeTask, id: ObjectIdentifier, url: URL?, status: Int, type: String, body: Data) {
        guard live.remove(id) != nil, let url else { return }
        let headers = [
            "Content-Type": type,
            "Content-Length": String(body.count),
            "Cache-Control": "no-store",
        ]
        guard let response = HTTPURLResponse(url: url, statusCode: status, httpVersion: "HTTP/1.1", headerFields: headers) else {
            task.didFailWithError(URLError(.badServerResponse))
            return
        }
        task.didReceive(response)
        task.didReceive(body)
        task.didFinish()
    }

    /// The bundled file a URL names, or nil when it would leave the `web` folder.
    private func fileURL(for url: URL) -> URL? {
        guard let root, url.host == Self.host else { return nil }
        var path = url.path
        if path.isEmpty || path.hasSuffix("/") { path += "index.html" }
        let file = root.appendingPathComponent(String(path.drop(while: { $0 == "/" }))).standardizedFileURL
        guard file.path.hasPrefix(root.path + "/") else { return nil }
        return file
    }

    private static func mediaType(forExtension ext: String) -> String {
        switch ext.lowercased() {
        case "html": return "text/html; charset=utf-8"
        case "js", "mjs": return "text/javascript; charset=utf-8"
        case "wasm": return "application/wasm"
        case "css": return "text/css; charset=utf-8"
        case "json", "webmanifest": return "application/json; charset=utf-8"
        case "svg": return "image/svg+xml"
        case "png": return "image/png"
        case "ico": return "image/x-icon"
        case "ttf": return "font/ttf"
        case "otf": return "font/otf"
        case "woff2": return "font/woff2"
        case "txt", "md": return "text/plain; charset=utf-8"
        default: return "application/octet-stream"
        }
    }
}
