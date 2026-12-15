import SwiftUI

/// 3dfusion Studio for iPad: one window holding the web build in a WKWebView.
@main
struct StudioApp: App {
    var body: some Scene {
        WindowGroup {
            StudioView()
                .ignoresSafeArea()
        }
    }
}

private struct StudioView: UIViewControllerRepresentable {
    func makeUIViewController(context: Context) -> StudioViewController {
        StudioViewController()
    }

    func updateUIViewController(_ controller: StudioViewController, context: Context) {}
}
