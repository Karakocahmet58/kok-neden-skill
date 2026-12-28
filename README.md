# kok-neden

Claude için bir hata ayıklama skill'i. Claude hatayı önce doğrudan düzeltir. Hata gitmezse ya da başka bir yer bozulursa kök nedeni deneyle kanıtlayıp kaynağında düzeltir. Talimatlar Türkçe.

A debugging skill for Claude. Claude first tries a direct fix. If the bug stays or something else breaks, it proves the root cause with an experiment and fixes it there. The instructions are in Turkish. [English section below.](#english)

[![CI](https://github.com/Karakocahmet58/kok-neden-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/Karakocahmet58/kok-neden-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-lightgrey.svg)](LICENSE)

## Türkçe

### Ne işe yarar

Claude önce hatayı her zamanki gibi düzeltir ve üç şeye bakar: bildirilen hata gitti mi, önceden geçen her şey yine geçiyor mu, düzeltme testlerin denemediği yakın bir koşulda da çalışıyor mu? Üçü de tamamsa yeni kodu hemen verir.

Biri tutmazsa ya da hata yalnızca susturulduysa değişikliğini geri alır ve kök nedeni araştırır:

1. Araştır: hata mesajının ve logun tamamını oku, son değişikliklere bak, hatayı yeniden üret.
2. İzini sür: değerin doğrudan yanlışa döndüğü ilk yeri bul.
3. Kanıtla: her hipotez için küçük, geri alınabilir bir deney yap ve hangi sonucun onu çürüteceğini baştan yaz.
4. Düzelt: kodu yazmadan önce doğru olması gereken davranışları listele, sonra değişikliği nedenin doğduğu yerde yap. Tutmayan düzeltme geri alınır, üstüne yama eklenmez. Küçük değişiklik onay beklemez, riskli olanda (veritabanı şeması, giriş kodu, yayındaki sistem gibi) Claude önce sorar.
5. Doğrula: ilk hata senaryosunu ve ilgili testleri tekrar çalıştır, düzeltmeyi testin kapsamadığı bir koşulda da dene.

İki hipotez tutmazsa Claude durup kanıtı baştan inceler. Kök nedeni özellikle istersen, hata daha önce düzeltilip geri geldiyse ya da ara sıra görülüyorsa doğrudan araştırmayla başlar.

Kuralların tamamı [SKILL.md](plugins/kok-neden/skills/kok-neden/SKILL.md) dosyasında.

### Durum

Sürüm 0.5.0, erken bir sürüm. Önce hızlı düzeltme deneme sırası bu sürümle geldi ve üç küçük vakada denendi ([TRIALS.md](TRIALS.md)). Daha eski sürümlerle iki deneme yapıldı:

- 0.1.0, özel bir projenin üç eski hatasında denendi. Commit başlıkları önceden biliniyordu, Chrome ve Windows davranışı Linux'ta taklit edildi.
- 0.3.0, tqdm, PySnooper ve Express'in rastgele seçilen üç eski hatasında denendi. Projelerin kendi düzeltmelerine en son bakıldı. Bu denemeleri [TRIALS.md](TRIALS.md) dosyasındaki adımlarla tekrarlayabilirsin.

Altısında da bulunan neden, projenin kendi düzeltmesiyle aynı çıktı. Açık kaynak projeleri Claude önceden biliyor olabilir. Skill olmadan aynı işin nasıl gideceği ölçülmedi, bunun için `evals/` klasöründe altı vaka hazır. Sen de denersen gördüğünü [issue](https://github.com/Karakocahmet58/kok-neden-skill/issues) olarak yazabilirsin.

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

Skill, hata düzeltme istediğinde kendiliğinden yüklenecek şekilde yazıldı. Örnek istekler:

- "Sayfa açılınca TypeError veriyor, şunu düzelt."
- "Testler dünden beri kırmızı. Nedenini bul."
- "Rapor toplamı yanlış çıkıyor, düzelt."

Hazır kodla denemek için [eklentinin README'sinde](plugins/kok-neden/README.md#example-prompts) açık kaynak projelerden üç gerçek hata var, projeleri indirme komutları [TRIALS.md](TRIALS.md) dosyasında.

Adıyla çağırmak için Claude Code'da eklenti olarak kurduysan `/kok-neden:kok-neden`, klasörü kopyaladıysan `/kok-neden` yaz.

### Sınırlar

- Hızlı düzeltme tutmazsa araştırma daha çok adım ister, düzeltme uzayabilir.
- Claude projeyi çalıştıramıyorsa düzeltmenin tuttuğunu bilemez. Skill bu durumda kodun denenmediğini söylemesini ister.
- Skill talimattan ibarettir. Claude'un her kurala her seferinde uyacağının garantisi yoktur.

### Geliştirme

Python 3.10 veya üstü ve PyYAML gerekir:

```bash
pip install -r requirements-dev.txt
python3 tools/validate.py     # Agent Skills kurallarına göre denetler
python3 tools/lint_prose.py README.md CHANGELOG.md CONTRIBUTING.md SECURITY.md TRIALS.md plugins/kok-neden/README.md
python3 tools/package.py      # dist/kok-neden.zip ve dist/kok-neden.skill üretir
python3 tools/eval.py --check # deneme vakalarını denetler, model çağırmaz
python3 tools/eval.py --case worker-time --runs 1   # skill'li ve skill'siz karşılaştırma
```

Son komut Claude hesabının kullanımından harcar. Seçenek vermezsen altı vakanın her biri skill'li ve skill'siz üçer kez çalışır.

`v` ile başlayan bir etiket gönderildiğinde GitHub Actions paketi bir Release'e ekler. Katkı için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bak.

### Lisans

[MIT](LICENSE).

## English

### What it does

Claude first fixes the bug the way it normally would, then checks three things: the reported bug is gone, everything that passed before still passes, and the fix holds under one nearby condition the tests do not cover. If all three hold, it hands over the new code right away.

If one fails, or the bug was only silenced, it reverts the change and looks for the root cause:

1. Investigate: read the whole error and log, check recent changes, reproduce the bug.
2. Trace: find the first place where a correct value turned wrong.
3. Prove: give each hypothesis a small, reversible experiment and write down which result would disprove it.
4. Fix: list the behavior that must hold before writing code, then make the change where the cause starts. A fix that fails is reverted, not patched over. Small changes go ahead. Claude asks first for risky ones, such as database schema, sign-in code or a live system.
5. Verify: run the original failure and the related tests again, and try the fix under a condition the test does not cover.

After two failed hypotheses Claude stops and reviews the evidence. It starts with the investigation when you ask for the root cause, when a bug came back after an earlier fix, or when it only happens now and then.

The instructions in [SKILL.md](plugins/kok-neden/skills/kok-neden/SKILL.md) are in Turkish. "Kök neden" means "root cause".

### Status

Version 0.5.0, an early version. The direct fix step is new in this version and was tried on three small cases ([TRIALS.md](TRIALS.md)). Earlier versions had two small rounds of trials:

- 0.1.0 was tried on three past bugs of a private project. The commit titles were known beforehand, and Chrome and Windows behavior was simulated on Linux.
- 0.3.0 was tried on three randomly picked past bugs of tqdm, PySnooper and Express. The projects' own fixes were opened last. You can repeat these with the steps in [TRIALS.md](TRIALS.md).

In all six the cause found matched the project's own fix. Claude may already know the open source projects. The same work without the skill was not measured. `evals/` has six cases ready for that. If you try it, please open an [issue](https://github.com/Karakocahmet58/kok-neden-skill/issues) with what you saw.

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

- When the direct fix fails, the investigation takes more steps, so the fix can take longer.
- If Claude can't run the project, it can't know that the fix works. The skill tells it to say that the code is untested.
- The skill is only instructions. Claude may not follow every rule every time.

### Compare with and without the skill

```bash
python3 tools/eval.py --check                      # checks the cases, calls no model
python3 tools/eval.py --case worker-time --runs 1  # one case, with and without the skill
```

The second command uses your Claude account. Without options, each of the six cases runs three times with the skill and three times without it.

### License

[MIT](LICENSE). See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute.
