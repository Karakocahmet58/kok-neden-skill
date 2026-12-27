# Contributing

Türkçe açıklama aşağıda.

## English

Issues and pull requests are welcome, in Turkish or English. The most useful report is a real bug where the skill helped or failed: what you asked, what Claude did, and what the cause turned out to be. Remove passwords, keys and private data from logs first.

Before you open a pull request, run the checks and add a line under "Unreleased" in `CHANGELOG.md`:

```bash
pip install -r requirements-dev.txt
python3 tools/validate.py
python3 tools/lint_prose.py README.md CHANGELOG.md CONTRIBUTING.md SECURITY.md TRIALS.md plugins/kok-neden/README.md
python3 tools/package.py
```

Contributions are shared under the MIT license.

## Türkçe

Issue ve pull request'ler Türkçe ya da İngilizce açılabilir. En çok işe yarayan bildirim, skill'in yardımcı olduğu ya da başarısız kaldığı gerçek bir hatadır: ne istedin, Claude ne yaptı, neden ne çıktı? Loglardan önce şifreleri, anahtarları ve özel verileri sil.

Pull request açmadan önce yukarıdaki kontrolleri çalıştır ve `CHANGELOG.md` dosyasında "Unreleased" altına bir satır ekle. Katkılar MIT lisansıyla paylaşılır.
