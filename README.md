# kok-neden

Claude için bir hata ayıklama skill'i. Claude'un, bir hatanın kök nedenini deneyle kanıtlamadan kalıcı kod değişikliği yapmamasını sağlar. Talimatlar Türkçe.

A debugging skill for Claude. It keeps Claude from making lasting code changes until the root cause of a bug is proven by an experiment. The instructions are in Turkish. [English section below.](#english)

[![CI](https://github.com/Karakocahmet58/kok-neden-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/Karakocahmet58/kok-neden-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-lightgrey.svg)](LICENSE)

## Türkçe

### Ne işe yarar

Bir hatayı düzeltmesi istendiğinde Claude bazen ilk şüphelendiği satırı değiştirir. Belirti kaybolur, neden yerinde kalır. Bu skill sırayı belirler:

1. Araştır: hata mesajının ve logun tamamını oku, son değişikliklere bak, hatayı yeniden üret.
2. İzini sür: değerin doğrudan yanlışa döndüğü ilk yeri bul.
3. Kanıtla: her hipotez için küçük, geri alınabilir bir deney yap ve hangi sonucun onu çürüteceğini baştan yaz.
4. Düzelt: kodu yazmadan önce doğru olması gereken davranışları listele, sonra değişikliği nedenin doğduğu yerde yap. Tutmayan düzeltme geri alınır, üstüne yama eklenmez. Küçük değişiklik onay beklemez, riskli olanda (veritabanı şeması, giriş kodu, yayındaki sistem gibi) Claude önce sorar.
5. Doğrula: ilk hata senaryosunu ve ilgili testleri tekrar çalıştır, düzeltmeyi testin kapsamadığı bir koşulda da dene.

İki hipotez tutmazsa Claude durup kanıtı baştan inceler. Yazım hatası gibi nedeni ortada olan hatalarda aynı adımlar bir iki cümlede geçilir.

Kuralların tamamı [SKILL.md](plugins/kok-neden/skills/kok-neden/SKILL.md) dosyasında.

### Durum

Sürüm 0.3.0. İlk sürüm (0.1.0) özel bir projenin geçmişinden alınan üç gerçek hatada denendi: Chrome'da sayfa çökmesi, vazgeçilen indirmenin hata sayılması ve Windows derlemesinde karakter kodlaması. Her birinde düzeltmeden önceki koda dönüldü. Bulunan neden, projede sonradan yapılan düzeltmeyle üçünde de aynı çıktı.

Denemeler küçük ve sınırlı. Hataların commit başlıkları önceden biliniyordu, bu da ipucu verdi. Chrome ve Windows davranışı Linux'ta taklit edildi. Skill olmadan aynı işin nasıl gideceği ölçülmedi.

0.2.0 ile gelen kurallar, açık kaynak projelerin sekiz eski hatası incelenerek yazıldı. 0.3.0, düzeltmenin ilk denemede doğru olması için kod yazılmadan önceki adımları ekledi. İki sürümün kuralları da henüz bir Claude oturumunda denenmedi. Ayrıntı [CHANGELOG.md](CHANGELOG.md) dosyasında. Sen de denersen gördüğünü [issue](https://github.com/Karakocahmet58/kok-neden-skill/issues) olarak yazabilirsin.

### Kurulum

Claude Code, eklenti olarak:

```bash
claude plugin marketplace add Karakocahmet58/kok-neden-skill
claude plugin install kok-neden@kok-neden-skill
```

Claude Code, yalnızca bir projede. Komutları projenin kök dizininde çalıştır:

```bash
git clone https://github.com/Karakocahmet58/kok-neden-skill.git /tmp/kok-neden-skill
mkdir -p .claude/skills
cp -r /tmp/kok-neden-skill/plugins/kok-neden/skills/kok-neden .claude/skills/
```

Sonunda dosya tam olarak şu yolda durmalı. `.claude` başka bir klasörün içinde kalırsa Claude Code skill'i bulamaz:

```text
proje-klasoru/
└── .claude/
    └── skills/
        └── kok-neden/
            └── SKILL.md
```

Bütün projelerinde kullanmak için aynı klasörü `~/.claude/skills/` altına kopyala.

Claude.ai: [eklentiler sayfasında](https://claude.ai/customize/plugins) Add > Add marketplace seç, `Karakocahmet58/kok-neden-skill` yaz ve listeden Kök Neden'i ekle.

### Kullanım

Hata düzeltme istediğinde skill kendiliğinden yüklenir. Örnek istekler:

- "Görünüm değişince sayfa Chrome'da çöküyor, düzelt."
- "İndirmeden vazgeçince hata mesajı çıkıyor, düzelt."
- "Windows derlemesi UnicodeEncodeError veriyor, Mac'te sorun yok. Nedenini bul."

Adıyla çağırmak için Claude Code'da eklenti olarak kurduysan `/kok-neden:kok-neden`, klasörü kopyaladıysan `/kok-neden` yaz.

### Sınırlar

- Araştırma hızlı bir tahminden daha çok adım ister, düzeltme uzayabilir.
- Claude projeyi çalıştıramıyorsa nedeni deneyle kanıtlayamaz. Skill bu durumda bunu açıkça söylemesini ister.
- Skill talimattan ibarettir. Claude'un her kurala her seferinde uyacağının garantisi yoktur.

### Geliştirme

Python 3.10 veya üstü ve PyYAML gerekir:

```bash
pip install -r requirements-dev.txt
python3 tools/validate.py     # Agent Skills kurallarına göre denetler
python3 tools/lint_prose.py README.md CHANGELOG.md CONTRIBUTING.md SECURITY.md plugins/kok-neden/README.md
python3 tools/package.py      # dist/kok-neden.zip ve dist/kok-neden.skill üretir
```

`v` ile başlayan bir etiket gönderildiğinde GitHub Actions paketi bir Release'e ekler. Katkı için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bak.

### Lisans

[MIT](LICENSE).

## English

### What it does

When asked to fix a bug, Claude sometimes changes the first line it suspects. The symptom goes away and the cause stays. This skill sets an order:

1. Investigate: read the whole error and log, check recent changes, reproduce the bug.
2. Trace: find the first place where a correct value turned wrong.
3. Prove: give each hypothesis a small, reversible experiment and write down which result would disprove it.
4. Fix: list the behavior that must hold before writing code, then make the change where the cause starts. A fix that fails is reverted, not patched over. Small changes go ahead. Claude asks first for risky ones, such as database schema, sign-in code or a live system.
5. Verify: run the original failure and the related tests again, and try the fix under a condition the test does not cover.

After two failed hypotheses Claude stops and reviews the evidence. Errors with an obvious cause, like a typo, get the same steps in a sentence or two.

The instructions in [SKILL.md](plugins/kok-neden/skills/kok-neden/SKILL.md) are in Turkish. "Kök neden" means "root cause".

### Status

Version 0.3.0. The first version (0.1.0) was tried on three real bugs from the history of one private project: a page crash in Chrome, a cancelled download reported as an error, and a character encoding failure in a Windows build. Each trial started from the code before the fix. In all three the cause found matched the fix the project had made.

The trials were small. The commit titles were known beforehand, which gave a hint. Chrome and Windows behavior was simulated on Linux. The same work without the skill was not measured.

The rules added in 0.2.0 were written after reading eight past bugs of open source projects. Version 0.3.0 added steps to take before writing code, so that the first fix is more likely to be correct. The rules of both versions have not been tried in a Claude session yet. See [CHANGELOG.md](CHANGELOG.md). If you try it, please open an [issue](https://github.com/Karakocahmet58/kok-neden-skill/issues) with what you saw.

### Install

Claude Code, as a plugin:

```bash
claude plugin marketplace add Karakocahmet58/kok-neden-skill
claude plugin install kok-neden@kok-neden-skill
```

Claude Code, in one project only. Run this in the project's root folder:

```bash
git clone https://github.com/Karakocahmet58/kok-neden-skill.git /tmp/kok-neden-skill
mkdir -p .claude/skills
cp -r /tmp/kok-neden-skill/plugins/kok-neden/skills/kok-neden .claude/skills/
```

The file must end up at `.claude/skills/kok-neden/SKILL.md` under the project root. For all your projects, copy the same folder into `~/.claude/skills/`.

Claude.ai: on the [plugins page](https://claude.ai/customize/plugins) choose Add > Add marketplace, enter `Karakocahmet58/kok-neden-skill`, then add Kök Neden from the list.

### Limits

- Investigation takes more steps than a quick guess, so a fix can take longer.
- If Claude can't run the project, it can't prove the cause by experiment. The skill tells it to say so.
- The skill is only instructions. Claude may not follow every rule every time.

### License

[MIT](LICENSE). See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute.
