# kok-neden-skill

Claude'un hatayı önce doğrudan düzeltmesini, düzeltme tutmazsa kök nedeni kanıtlayıp kaynağında düzeltmesini sağlayan Türkçe skill. Claude Code eklentisi olarak dağıtılıyor.

Önce `notlar/DEVAM.md` varsa onu oku: nerede kalındığı ve sıradaki işler orada. O klasör git'e girmez.

## Yapı

- `plugins/kok-neden/skills/kok-neden/SKILL.md`: skill'in kendisi. Kurallarını kullanıcıya sormadan değiştirme.
- `plugins/kok-neden/`: kullanıcılara giden eklenti. Anthropic'in dizini yalnızca bu klasörü okur, README'si tanıtım metni olur.
- `.claude-plugin/marketplace.json`: Claude Code eklenti pazarı dosyası.
- `evals/`: skill'li ve skill'siz karşılaştırma vakaları. `tools/eval.py` bunları eklentinin geçici bir kopyasında çalıştırır.
- `TRIALS.md`: herkesin tekrarlayabileceği denemeler.
- `tools/`: denetim, ölçüm ve paketleme betikleri.

## Komutlar

Windows'ta `python3` yerine `python` gerekebilir.

```bash
pip install -r requirements-dev.txt
python3 tools/validate.py
python3 tools/lint_prose.py README.md CHANGELOG.md CONTRIBUTING.md SECURITY.md TRIALS.md plugins/kok-neden/README.md
claude plugin validate --strict --profile directory plugins/kok-neden
python3 tools/check_text.py
python3 tools/eval.py --check
python3 tools/package.py
claude --plugin-dir plugins/kok-neden   # skill'i yüklü bir oturumda dener
```

## Kurallar

- Her değişiklikten sonra denetimleri çalıştır, sonra commit at.
- GitHub'a yüklemeden önce neyin gideceğini göster ve kullanıcının onayını al. Depo herkese açık.
- README Türkçe ve İngilizce. Birini değiştirince ötekini de güncelle.
- Metinlerde uzun tire, abartılı övgü ve başlıklarda emoji kullanma.
- Denenmemiş bir şeyi denenmiş gibi yazma. Deneme yapılan özel projelerin adını herkese açık dosyalara koyma.
- Eklentinin `name` alanını değiştirme. Yayımlanan sürümde `plugin.json` içindeki `version` alanını artır ve `CHANGELOG.md` dosyasına yaz.
- Eklenti klasöründeki hiçbir metne kurulum adımı, kabuk komutu ya da paket yöneticisi adı yazma. Anthropic'in dizini 0.4.0'ı bu yüzden reddetti. Böyle adımlar depo README'sine ya da `TRIALS.md` dosyasına gider. Web adresi ve iki kelimeyi birleştiren eğik çizgi de yazma, dizin bunları işaretleyebilir.
- Yayındaki sürüme göre değişen satırları `python3 tools/check_update.py YAYINDAKI_COMMIT` ile denetle. Dizin noktadan sonraki boşluğu yok sayıyor gibi görünüyor: "5. Doğrula" yazısını `5.do` adresi sanıp güncellemeyi reddetti.
- Ana dala göndermek dizindeki eklentiye yeni sürüm demektir. Önce ayrı bir dala koy ve dizinin doğrulama adımından geçir.
- Eklenti klasörüne betik, hook, MCP sunucusu ya da anahtar örneği ekleme. `.gitattributes` dosyası da ekleme, Anthropic'in denetimine takılabilir.
