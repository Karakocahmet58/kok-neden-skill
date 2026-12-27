# Kök Neden

A debugging skill for Claude. When you ask Claude to fix a bug, it has to find the cause and prove it with an experiment before it makes a lasting code change. "Kök neden" is Turkish for "root cause". The instructions are written in Turkish, and the skill also loads for requests like "fix this" in English.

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

- "Görünüm değişince sayfa Chrome'da çöküyor, düzelt." (The page crashes in Chrome when the view changes, fix it.)
- "Cancelling a download shows an error message. Fix this."
- "Windows derlemesi UnicodeEncodeError veriyor, Mac'te sorun yok. Nedenini bul." (The Windows build fails with UnicodeEncodeError and the Mac build is fine. Find the cause.)

In Claude Code you can also call it by name with `/kok-neden:kok-neden`.

## Limits

- This is an early version. Version 0.1.0 was tried on three past bugs of one private project, the kinds in the example prompts above. The cause found matched the project's own fix each time. The commit titles were known beforehand, Chrome and Windows behavior was simulated on Linux, and work without the skill was not measured. The rules added in 0.2.0 and 0.3.0 have not been tried in a Claude session yet.
- Investigation takes more steps than a quick guess, so fixes can take longer.
- If Claude can't run the project, it can't prove the cause by experiment. The skill tells it to say so.

## Data and permissions

The plugin is one Markdown instruction file. It has no scripts, hooks or MCP servers, collects no data and connects to no service. Claude runs your project's own commands under the permissions you give it.

## Help

If the skill doesn't load, mention it by name in your message. Report problems at [GitHub issues](https://github.com/Karakocahmet58/kok-neden-skill/issues), and security problems as described in [SECURITY.md](https://github.com/Karakocahmet58/kok-neden-skill/blob/main/SECURITY.md).

## Türkçe

Bu skill, kök neden kanıtlanmadan kalıcı kod değişikliği yapılmasını engelleyen kurallar içerir. Claude hatayı yeniden üretir, yanlış değerin ilk ortaya çıktığı yeri bulur, nedeni küçük ve geri alınabilir bir deneyle sınar. Sonra kaynağında düzeltir ve ilk senaryoyu tekrar çalıştırır.

Küçük düzeltmeyi kendisi yapar. Veri silme, veritabanı şeması, giriş ve yetki kodu ya da yayındaki sistem gibi riskli konularda önce onay ister. İki hipotez tutmazsa durup kanıtı baştan inceler.

Bu erken bir sürümdür. 0.1.0 özel bir projenin üç eski hatasında denendi ve bulunan neden üçünde de projenin kendi düzeltmesiyle aynı çıktı. 0.2.0 ve 0.3.0 ile eklenen kurallar henüz bir Claude oturumunda denenmedi. Denemelerin sınırları yukarıdaki Limits bölümünde yazıyor. Eklentide betik yoktur, veri toplamaz, hiçbir servise bağlanmaz.
