import Foundation
import PDFKit
let doc=PDFDocument(url: URL(fileURLWithPath:"../../winkler-pairs/winkler-pairs.pdf"))!
for i in [1,3] {
 for line in doc.page(at:i)!.string!.components(separatedBy:"\n") {
 if line.contains("₂") || line.contains("α") || line.contains("β") || line.contains("P_i") || line.contains("Pᵢ") || line.contains("SP") {print(line)}
 }
}
