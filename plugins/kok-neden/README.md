# Kök Neden

A debugging skill for Claude. When you ask Claude to fix a bug, it has to find the cause and prove it with an experiment before it makes a lasting code change. "Kök neden" is Turkish for "root cause". The instructions are written in Turkish, and Claude reports in the language you write in. The skill is meant to load for requests like "fix this" in English too.

Claude'a bir hatayı düzeltmesini söylediğinde önce nedeni bulup deneyle kanıtlamasını, sonra düzeltmesini sağlayan skill. [Türkçe açıklama aşağıda.](#türkçe)

## What it does

1. Investigates: reads the whole error and log, checks recent changes and reproduces the bug.
2. Traces the wrong value back to the first place it went wrong.
3. Proves the cause: each hypothesis gets a small, reversible experiment and a result that would disprove it. After two failed hypotheses Claude stops and reviews the evidence.
4. Lists the behavior that must hold after the fix, then fixes the cause where it starts. A fix that fails is reverted, not patched over. Small changes go ahead. Claude asks first for risky ones, such as database schema, sign-in or production changes.
5. Verifies by running the original failure again, along with the related tests, and tries the fix under a condition the test does not cover.

Small errors with an obvious cause, like a typo, get the same steps in a sentence or two.

## Install in Claude Code

```
/plugin install kok-neden --marketplace Karakocahmet58/kok-neden-skill
```

Other ways to install are in the [repository README](https://github.com/Karakocahmet58/kok-neden-skill#install).

## Example prompts

Each example is a real bug in a public project at a fixed commit. Version 0.3.0 was tried on the same three bugs, starting from their failing tests. The results are in [TRIALS.md](https://github.com/Karakocahmet58/kok-neden-skill/blob/main/TRIALS.md). Get the code, open Claude in that folder and paste the prompt.

1. Progress bar crash in tqdm:

   ```bash
   git clone https://github.com/tqdm/tqdm && cd tqdm
   git checkout bef86db56654d271838b145ad77f7040a73a7b4d
   ```

   "`for i in tqdm(range(3)): pass` crashes with TypeError: object of type 'NoneType' has no len(). Colored descriptions also get an extra reset code at the end of the line. Fix this."

2. Log file crash in PySnooper (needs the packages `decorator`, `future` and `six`):

   ```bash
   git clone https://github.com/cool-RR/PySnooper && cd PySnooper
   git checkout 6e3d797be3fa0a746fb5b1b7c7fea78eb926c208
   ```

   "`@pysnooper.snoop('/tmp/snoop.log')` ile dosyaya yazdırınca NameError alıyorum, ekrana yazdırınca sorun yok. Şunu düzelt." (Writing the log to a file gives a NameError, printing to the screen works. Fix this.)

3. Unclear error in Express (run `npm install` first):

   ```bash
   git clone https://github.com/expressjs/express && cd express
   git checkout c3fb7e5adc1fd40e301ed1e25f0d5b5a393d0295
   ```

   "Rendering a view called `page.send` fails with 'this.engine is not a function', which tells me nothing. Find the cause and make the error say what is wrong."

In Claude Code you can also call the skill by name with `/kok-neden:kok-neden`.

## Troubleshooting

- The skill did not load: mention "kok-neden" in your message or call it by name. In Claude Code, run `/reload-plugins` after installing.
- Claude says it cannot prove the cause: it could not run the project. Give it the exact error text, the steps and the versions, or open the project where Claude can run commands.
- Claude stops and asks before the fix: the change touches data, sign-in code, a live system or more than one reasonable solution. Answer the question and it goes on.
- The investigation is too long for a small bug: say that the cause is known and name the line. Claude still checks it before changing code.

## Limits

- This is an early version. Version 0.1.0 was tried on three past bugs of a private project and 0.3.0 on the three public bugs above. Claude found the cause each time. These were small trials by the author, and Claude may already know the public projects. Whether the skill does better than Claude alone has not been measured.
- Investigation takes more steps than a quick guess, so fixes can take longer.
- If Claude can't run the project, it can't prove the cause by experiment. The skill tells it to say so.

## Data and permissions

The plugin is one Markdown instruction file. It has no scripts, hooks or MCP servers, collects no data and connects to no service. Claude runs your project's own commands under the permissions you give it.

## Help

If the skill doesn't load, mention it by name in your message. Report problems at [GitHub issues](https://github.com/Karakocahmet58/kok-neden-skill/issues), and security problems as described in [SECURITY.md](https://github.com/Karakocahmet58/kok-neden-skill/blob/main/SECURITY.md).

## Türkçe

Bu skill, kök neden kanıtlanmadan kalıcı kod değişikliği yapılmasını engelleyen kurallar içerir. Claude hatayı yeniden üretir, yanlış değerin ilk ortaya çıktığı yeri bulur, nedeni küçük ve geri alınabilir bir deneyle sınar. Sonra kaynağında düzeltir ve ilk senaryoyu tekrar çalıştırır.

Küçük düzeltmeyi kendisi yapar. Veri silme, veritabanı şeması, giriş ve yetki kodu ya da yayındaki sistem gibi riskli konularda önce onay ister. İki hipotez tutmazsa durup kanıtı baştan inceler.

Örnek istekler yukarıdaki Example prompts bölümünde. Üçü de herkese açık projelerden, sabit bir commit'teki gerçek hatalar. Skill yüklenmezse mesajında "kok-neden" yaz.

Bu erken bir sürümdür. 0.1.0 özel bir projenin üç eski hatasında, 0.3.0 yukarıdaki üç açık kaynak hatasında denendi. Neden her seferinde bulundu. Bunlar küçük denemeler ve skill'in Claude'dan tek başına daha iyi sonuç verip vermediği ölçülmedi. Eklentide betik yoktur, veri toplamaz, hiçbir servise bağlanmaz.
