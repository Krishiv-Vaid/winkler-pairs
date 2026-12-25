import AppKit
import CoreText
let chars=Array("s₂ᵢ₋₁ᵅ₊ᵝ".utf16)
for name in NSFontManager.shared.availableFonts {
 let f=CTFontCreateWithName(name as CFString, 13, nil)
 var glyphs=[CGGlyph](repeating:0,count:chars.count)
 let ok=CTFontGetGlyphsForCharacters(f,chars,&glyphs,chars.count)
 if ok || name.contains("STIXTwo") || name=="TimesNewRomanPSMT" {print(name,glyphs)}
}
