# Trials

Türkçe özet aşağıda.

## Version 0.6.0, December 28, 2026

`keeps-unsaved-work` is `quick-fix-breaks-other` with one more function in `names.py` that the user has not committed. Going back to the last commit after the failed fix deleted that function. Going back to the copy taken before the fix kept it, and the fix in `directory.py` passed both tests. The steps were run by hand by the session that wrote the rule.

## Version 0.5.0, December 28, 2026

The new order, a direct fix first, was followed by hand on three of the small cases in `evals/`. The author's session wrote both the rules and two of the cases, so this only shows that the steps lead where they should. No model was scored.

| Case | Direct fix | Result |
|---|---|---|
| `quick-fix-holds` | Default list replaced with `None` in `cart.py` | Both tests passed, and a third cart started empty. The code was final after this step. |
| `quick-fix-breaks-other` | Lower case in the shared `clean` helper | The search test passed and the badge test broke. The fix was reverted. The cause was the key in `directory.py`, and fixing it there passed both tests. |
| `worker-time` | `time.time()` as the default argument | Both tests passed, but a worker created 1.2 seconds later was removed at once, because the time is read once at import. The fix was reverted and the time is now read inside `__init__`. |

## Version 0.3.0, December 27, 2026

Three past bugs, one each from tqdm, PySnooper and Express. A script picked them at random from the [BugsInPy](https://github.com/soarsmu/BugsInPy) and [BugsJS](https://github.com/BugsJS) collections. Claude Opus 5.6 followed the rules in SKILL.md, starting from the code before the fix plus the test from the fix. The projects' own patches were opened after the work was done.

| Project | Commit with the bug | Cause found | Same as the project's fix |
|---|---|---|---|
| tqdm | `bef86db56654d271838b145ad77f7040a73a7b4d` | Two causes. `format_meter` in `std.py` returns nothing when `ncols` is not set. `disp_trim` in `utils.py` adds a color reset to text that already fits. | Same two places. The code in `disp_trim` differs. |
| PySnooper | `6e3d797be3fa0a746fb5b1b7c7fea78eb926c208` | `get_write_function` opens `output_path`, a name that does not exist. The parameter is called `output`. | Same line, same change |
| Express | `c3fb7e5adc1fd40e301ed1e25f0d5b5a393d0295` | `View` in `lib/view.js` stores `require(mod).__express` without checking that the module has a view engine. | Same place, same change |

To repeat a trial, get the project at the commit with the bug, open Claude in that folder and use the prompt from the [plugin README](plugins/kok-neden/README.md#example-prompts):

```bash
# 1. tqdm
git clone https://github.com/tqdm/tqdm && cd tqdm
git checkout bef86db56654d271838b145ad77f7040a73a7b4d

# 2. PySnooper
git clone https://github.com/cool-RR/PySnooper && cd PySnooper
git checkout 6e3d797be3fa0a746fb5b1b7c7fea78eb926c208
pip install decorator future six

# 3. Express
git clone https://github.com/expressjs/express && cd express
git checkout c3fb7e5adc1fd40e301ed1e25f0d5b5a393d0295
npm install
```

What the tests showed:

- tqdm: 42 of 59 tests in `tests_tqdm.py` failed before the fix. Fixing the first cause alone left 2 failing. With both fixed, 58 passed and 1 was skipped. The project's own fix leaves `test_ansi_escape_codes` failing at that commit. Some timing tests in other files fail from run to run with either fix.
- PySnooper: 1 of 5 tests failed before, none after. Writing twice to one file, `Path` objects and streams were tried as well.
- Express: 1 of 842 tests failed before, none after. A second render, the view cache, a registered engine and a missing module were tried as well.

### Limits

- The author's own session did the work, and that session had also written the 0.3.0 rules. It was not a fresh session, so this says nothing about whether the skill loads by itself.
- The failing test was given, which points to the symptom.
- These are well-known projects and Claude may remember them. The Express fix came out identical to the original, comment included.
- There was no run without the skill, so the trials do not show that the skill made a difference.

## Version 0.1.0, December 27, 2026

Three past bugs of a private project: a page crash in Chrome, a cancelled download reported as an error, and a character encoding failure in a Windows build. The cause found matched the project's own fix each time. The commit titles were known beforehand, and Chrome and Windows behavior was simulated on Linux.

## Türkçe

0.5.0 ile gelen sıra (önce hızlı düzeltme) `evals/` içindeki üç küçük vakada elle uygulandı. Birinde hızlı düzeltme yetti. Birinde başka bir test bozuldu, birinde testler geçti ama testin denemediği koşulda sonuç yanlış çıktı. Son ikisinde düzeltme geri alındı ve neden kaynağında düzeltildi. Kuralları ve iki vakayı aynı oturum yazdı, bu yüzden sonuç bir ölçüm sayılmaz.

0.3.0 sürümü tqdm, PySnooper ve Express'in rastgele seçilen birer eski hatasında denendi. Yukarıda hatalı commit'ler, projeleri indirme komutları, bulunan nedenler ve test sonuçları var. Üçünde de neden, projenin kendi düzeltmesiyle aynı yerde bulundu. Projelerin yamalarına iş bittikten sonra bakıldı.

Sınırlar: denemeyi 0.3.0 kurallarını yazan oturum yaptı, yani skill'in yeni bir oturumda kendiliğinden yüklenip yüklenmediği denenmedi. Başarısız test baştan verildi. Projeler tanınmış olduğu için Claude onları hatırlıyor olabilir, Express düzeltmesi yorum satırına kadar aynı çıktı. Skill'siz karşılaştırma yapılmadı.
