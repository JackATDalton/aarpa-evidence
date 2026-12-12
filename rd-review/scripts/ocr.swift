import Foundation
import PDFKit
import Vision
import AppKit
let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
for i in 0..<doc.pageCount {
 let page = doc.page(at:i)!
 let rect = page.bounds(for:.mediaBox)
 let img = page.thumbnail(of:NSSize(width:rect.width*2,height:rect.height*2), for:.mediaBox)
 var bounds = CGRect(origin:.zero,size:img.size)
 guard let cg = img.cgImage(forProposedRect:&bounds,context:nil,hints:nil) else {continue}
 let req = VNRecognizeTextRequest()
 req.recognitionLevel = .accurate
 try VNImageRequestHandler(cgImage:cg).perform([req])
 for r in req.results ?? [] {if let text = r.topCandidates(1).first { print(text.string) }}
}
