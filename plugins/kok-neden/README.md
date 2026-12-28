# Kök Neden

A debugging skill for Claude. When you ask Claude to fix a bug, it first tries a direct fix. If the bug is gone and nothing else broke, you get the new code right away. If not, Claude takes the fix back, proves the root cause with an experiment and fixes it there. "Kök neden" is Turkish for "root cause". The instructions are written in Turkish, and Claude reports in the language you write in. The skill is meant to load for requests like "fix this" in English too.

Claude'a bir hatayı düzeltmesini söylediğinde önce doğrudan düzeltmeyi denemesini, tutmazsa kök nedeni bulup onu düzeltmesini sağlayan skill. Türkçe açıklama aşağıda.

## What it does

First, a direct fix. Claude runs the failure and the tests before the change, fixes the code, then checks three things: the reported bug is gone, everything that passed before still passes, and the fix also holds under one nearby condition that the tests do not cover. If all three hold, it hands over the code with a short note.

If one of them fails, or the bug was only silenced, Claude goes back to the copy it took before the change, so your uncommitted work stays, and starts an investigation:

1. Investigates: reads the whole error and log, checks recent changes and reproduces the bug.
2. Traces the wrong value back to the first place it went wrong.
3. Proves the cause: each hypothesis gets a small, reversible experiment and a result that would disprove it. After two failed hypotheses Claude stops and reviews the evidence.
4. Lists the behavior that must hold after the fix, then fixes the cause where it starts.
5. Verifies by running the original failure and the related tests again.

It goes straight to the investigation when you ask for the root cause, when a bug came back after an earlier fix, or when it only happens now and then. Claude asks before risky changes, such as database schema, sign-in or production changes, on both paths.

If Claude cannot run the project, it gives you the code, says that it is untested and tells you what to run.

## Example prompts

Each example is a real bug in a public project at a fixed commit. Start Claude in a copy of the project at that commit and paste the prompt. Version 0.3.0 was tried on the same three bugs, starting from their failing tests. The steps to get each project and the results are in the trial notes, the TRIALS file of the project on GitHub.

1. A crash in tqdm, a progress bar library for Python. Commit `bef86db56654d271838b145ad77f7040a73a7b4d`.

   "The progress bar crashes on the first step with TypeError: object of type 'NoneType' has no len(). Colored descriptions also get an extra color reset at the end of the line. Fix this."

2. A crash in PySnooper, a debugging tool for Python. Commit `6e3d797be3fa0a746fb5b1b7c7fea78eb926c208`.

   "Logu dosyaya yazdırınca NameError alıyorum, ekrana yazdırınca sorun yok. Şunu düzelt." (Writing the log to a file gives a NameError, printing to the screen works. Fix this.)

3. An unclear error in Express, a web framework for Node. Commit `c3fb7e5adc1fd40e301ed1e25f0d5b5a393d0295`.

   "Rendering a view whose file extension belongs to a module without a view engine fails with a TypeError that tells me nothing. Find the cause and make the error say what is wrong."

You can also call the skill by its name, kok-neden.

## Troubleshooting

- The skill did not load: mention "kok-neden" in your message, or start a new session after you add the plugin.
- Claude says it cannot prove the cause: it could not run the project. Give it the exact error text, the steps and the versions, or open the project where Claude can run it.
- Claude stops and asks before the fix: the change touches data, sign-in code, a live system or more than one reasonable solution. Answer the question and it goes on.
- You want the cause and not only the fix: ask for the root cause. Claude then skips the direct fix.

## Limits

- This is an early version. Version 0.1.0 was tried on three past bugs of a private project and 0.3.0 on the three public bugs above. Claude found the cause each time. These were small trials by the author, and Claude may already know the public projects. Whether the skill does better than Claude alone has not been measured.
- The two step order is new in 0.5.0. The trials above were made with earlier versions that always investigated first.
- When the direct fix fails, the investigation takes more steps, so the fix can take longer.
- If Claude can't run the project, it can't prove the cause by experiment. The skill tells it to say so.

## Data and permissions

The plugin is one instruction file in plain text. It contains no code, collects no data and connects to no service. While it investigates a bug, Claude runs your project and its tests with the access you give it.

## Help

If the skill doesn't load, mention it by name in your message. Please report problems as an issue on the project's GitHub page, which the listing links to. For a security problem, open an issue without the details and the maintainer will arrange a private way to share them.

## Türkçe

Claude önce hatayı doğrudan düzeltir. Bildirilen hata gittiyse, önceden geçen testler yine geçiyorsa ve düzeltme testlerin denemediği yakın bir koşulda da çalışıyorsa yeni kodu hemen verir. Biri tutmazsa değişikliğini geri alır, kök nedeni küçük ve geri alınabilir deneylerle kanıtlar ve kaynağında düzeltir.

Küçük düzeltmeyi kendisi yapar. Veri silme, veritabanı şeması, giriş ve yetki kodu ya da yayındaki sistem gibi riskli konularda önce onay ister. İki hipotez tutmazsa durup kanıtı baştan inceler.

Örnek istekler yukarıdaki Example prompts bölümünde. Üçü de herkese açık projelerden, sabit bir commit'teki gerçek hatalar. Skill yüklenmezse mesajında "kok-neden" yaz.

Bu erken bir sürümdür. 0.1.0 özel bir projenin üç eski hatasında, 0.3.0 yukarıdaki üç açık kaynak hatasında denendi. Neden her seferinde bulundu. İki yollu çalışma 0.5.0 ile geldi, o denemelerde yoktu. Bunlar küçük denemeler ve skill'in Claude'dan tek başına daha iyi sonuç verip vermediği ölçülmedi. Eklentide kod yoktur, veri toplamaz, hiçbir servise bağlanmaz.
