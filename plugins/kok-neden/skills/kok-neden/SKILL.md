---
name: kok-neden
description: 'Hata düzeltme isteği, çökme, yanlış sonuç, başarısız test ya da derleme, regresyon, "çalışmıyor", "şunu düzelt" veya "fix this" geldiğinde kullan: önce hatayı doğrudan düzeltmeyi dene. Hata gitmezse ya da başka bir yer bozulursa kök nedeni deneyle kanıtla ve kaynağında düzelt.'
license: MIT
---

# Önce düzelt, tutmazsa kök nedeni bul

İki yol var:

1. **Hızlı düzeltme.** Hatayı her zamanki gibi çöz. Hata gittiyse ve başka bir hata çıkmadıysa yeni kodu hemen ver.
2. **Kök neden araştırması.** Hızlı düzeltme tutmazsa onu geri al, kök nedeni kanıtla ve kaynağında düzelt.

Hangi yolda olduğunu çalıştırdığın denetimin sonucu belirler.

İki yolda da geçerli:

- Bir komutu çalıştırmadan önce etkisini düşün. Test ya da betik gerçek veritabanına veya dış servise yazıyorsa çalıştırma, önce sor.
- Kullanıcının kaydedilmemiş çalışmasını koru. Dosyayı değiştirmeden önce o anki hâlini proje dışında geçici bir yere kopyala. Geri alırken bu kopyaya dön, sürüm kontrolündeki son hâline dönme. Yoksa kullanıcının henüz commit'lemediği iş silinir.
- Birbirinden bağımsız birden fazla hata bildirildiyse her birini ayrı ele al. Biri araştırma gerektirirse tutan düzeltmeleri geri alma.

## Hızlı düzeltme

1. Kod değiştirmeden önce hatayı çalıştırıp gör ve testlerin o anki sonucunu not et. Hangi hataların zaten var olduğunu bilmezsen yeni bir hata çıkardığını anlayamazsın. Hatayı göremiyorsan düzeldiğini de göremezsin, araştırmaya geç.
2. İlgili kodu oku ve doğrudan düzelt. Bu yolda hipotez tablosu ve uzun rapor yok.
3. Denetle:
   - Bildirilen hata aynı koşullarda gitti mi?
   - Bütün testler ve derleme en az eskisi kadar iyi mi? Önceden geçen her şey yine geçmeli. Projede test yoksa değişikliğin dokunduğu işlevi küçük bir komutla çalıştır. Testlerin tamamı çok uzun sürüyorsa ilgili olanları çalıştır ve hangilerini çalıştırmadığını yaz.
   - Testin denemediği yakın bir koşulda da doğru çalışıyor mu? Birini seç: ikinci çağrı, araya zaman girmesi, sınır değeri ya da değiştirdiğin kodu kullanan başka bir yer.

Üçünün de cevabı evetse yeni kodu hemen ver. Hatanın nedenini, ne değiştiğini, neyi çalıştırdığını ve değişikliğin etkilediği başka yerleri birkaç cümleyle yaz. Araştırmaya geçme.

Şu durumlarda hızlı düzeltme tutmamıştır:

- Bildirilen hata sürüyor.
- Hata gitti ama başka bir test, dosya ya da özellik hata veriyor. Bir test bazen geçip bazen kalıyorsa onu değişikliğinden önceki kopyada da birkaç kez çalıştır, eskiden de öyleyse sayma ve kullanıcıya bildir.
- Testler geçiyor ama denediğin yakın koşulda yanlış sonuç çıkıyor.
- Hata yalnızca susturuldu: yakalanıp yutuldu, test değiştirildi ya da atlandı, uyarı kapatıldı.

O zaman ikinci bir hızlı deneme yapma. Aldığın kopyaya dön, neyi değiştirdiğini ve ne gördüğünü not et. Bu sonuç araştırmanın ilk kanıtıdır. Kök neden araştırmasına geç.

Hızlı düzeltmeyi atlayıp doğrudan araştırmaya başla:

- Kullanıcı kök nedeni istiyorsa ya da aynı hata daha önceki bir düzeltmeden sonra geri geldiyse
- Hata ara sıra görülüyorsa, çünkü bir kez geçmesi düzeldiğini göstermez
- Düzeltme, 4. aşamadaki onay listesine giriyorsa. O listedeki değişiklikler hızlı düzeltme olarak da onaysız yapılmaz

Projeyi çalıştıramıyorsan düzeltmenin tuttuğunu bilemezsin. Kodu ver, denenmediğini açıkça söyle ve kullanıcıya neyi çalıştıracağını yaz. Hata sürerse araştırmaya geç.

## Kök neden araştırması

Buradan sonra kök neden kanıtlanmadan kalıcı kod değişikliği yapma. Hızlı düzeltme tutmadıysa ilk tahmin yanlış ya da eksiktir. İkinci bir tahmin belirtiyi gizler ve asıl nedeni bulmayı zorlaştırır.

Kök neden, ortadan kaldırıldığında hatanın oluşmadığı kaynaktır. Hatanın göründüğü satır çoğu zaman yalnızca sonucun ortaya çıktığı yerdir.

Okuma, log toplama, geçici log satırı ve geri alınabilir teşhis deneyleri araştırma sırasında serbesttir.

Araştırmanın boyunu hataya göre ayarla. Hızlı düzeltmenin sonucu nedeni açıkça gösterdiyse aşamaları kısa geç, kanıt yine gerekir. Neden belirsizse ya da birden fazla parçayı ilgilendiriyorsa aşamaların tamamını uygula.

## 1. Araştır

1. Beklenen ve gerçekleşen davranışı birer cümleyle yaz.
2. Hata mesajını, stack trace'i ve ilgili logu baştan sona oku. İlk hatayı, onun yol açtığı sonraki hatalardan ayır.
3. Sürüm kontrolünün durumuna ve son değişikliklere bak.
4. İlgili kodu, testleri ve yapılandırmayı incele.
5. Hatayı en az adımla yeniden üret. Mümkünse başarısız olan bir teste çevir.

Hatayı yeniden üretemiyorsan ortamı, veriyi, sürümleri ve zamanlamayı karşılaştır. Eksik kalan bilgiyi kullanıcıdan iste: tam hata metni, adımlar, cihaz ya da ortam.

## 2. İzini sür

Hatanın göründüğü noktadan geriye doğru git. Her adımda "Bu değer buraya gelmeden önce doğru muydu?" diye sor. Doğrudan yanlışa döndüğü ilk yeri bul. Bu yer, hatanın göründüğü dosyadan farklı bir dosyada, ortak bir yardımcı fonksiyonda ya da bir bağımlılıkta olabilir.

Duruma uyanlara bak:

- Çağrı zinciri, girdiler ve ara değerler
- API yanıtları ve veritabanı sorguları
- Asenkron işlemler ve çalışma sırası
- Bağımlılık sürümleri, ortam değişkenleri, platform farkları
- Önbellek ve eski derleme çıktıları
- Takılma ve zaman aşımında işlemin hangi satırda beklediği
- Yavaşlıkta girdi büyüdükçe sürenin nasıl arttığı

Daha önce çalışıyorsa neyin değiştiğini ara: commit geçmişi, sürümler arasındaki fark, gerekirse ayrı bir çalışma kopyasında commit'ler arasında ikili arama (bisect). Projede çalışan benzer bir kod varsa bozuk olanla karşılaştır. Kütüphane davranışını tahmin etme, kullanılan sürümün belgesine ya da kaynağına bak.

## 3. Kanıtla

Her olası neden için kısa bir hipotez yaz:

- **İddia:** Neden X.
- **Dayanak:** Bunu düşündüren bulgu.
- **Deney:** Sınamak için yapılacak en küçük, geri alınabilir şey.
- **Çürütme ölçütü:** Hangi sonuç bu iddiayı yanlış çıkarır?

Bilinen bir projede hatırladığın yama da bir hipotezdir. Onu da deneyle sına.

Deneyde her seferinde tek değişkeni değiştir. Hipotez çürürse onu bırak ve kopyaya dön.

Birden fazla hipotez varsa kaydını tut:

| No | Hipotez | Deney | Gözlem | Durum |
|----|---------|-------|--------|-------|

Durum doğrulandı, çürütüldü ya da belirsiz olabilir.

### Düzeltmeye geçiş koşulu

Dört sorunun cevabı da kanıta dayanıyorsa 4. aşamaya geç:

1. Hata hangi satırda ya da ayarda doğuyor?
2. Bu neden, görülen belirtilerin hepsini açıklıyor mu? Açıklamıyorsa ikinci, bağımsız bir neden ara ve her nedeni tek başına sına.
3. Hata neden şimdi ya da yalnızca bu koşulda çıkıyor?
4. Nedeni ortadan kaldıran ya da tetikleyen bir deneyde sonuç beklendiği gibi değişti mi?

Dördüncü deney yapılamıyorsa nedenini söyle ve kanıtın hangi noktada zayıf kaldığını belirt.

### İki hipotez tutmazsa

Dur. Varsayımları, logu ve yeniden üretme adımlarını baştan gözden geçir, araştırma alanını genişlet. Kullanıcıya eldeki kanıtı ve belirsizliği kısaca yaz. Yeni bir kanıt bulursan yeni hipotez kur, aynı yaklaşımı tekrarlama.

## 4. Düzelt

Kodu yazmadan önce:

1. Düzeltmeden sonra doğru olması gereken davranışları listele: bildirilen hata, sınır değerleri, sonraki çağrılar ve bozulmaması gereken mevcut davranış.
2. Birden fazla düzeltme yolu varsa her birini bu listeye göre karşılaştır. Listenin tamamını karşılayan en küçük değişikliği seç.

Sonra kullanıcıya nedeni, kanıtı ve yapacağın düzeltmeyi kısaca yaz.

Değişiklik küçük, görev kapsamında ve kolay geri alınabilir ise onay beklemeden uygula. Şu durumlarda uygulamadan önce açık onay al:

- Veri silme, dönüştürme ya da veritabanı şeması değişikliği
- Yayındaki sistemi veya gerçek kullanıcıları etkileyen işlem
- Giriş, yetki ya da güvenlik kodu
- Mimari, genel arayüz, büyük bağımlılık ya da sürüm değişikliği
- İstenen kapsamı aşan iş
- Karşılaştırmadan sonra birbirinden belirgin farklı birden fazla makul çözüm kalması

Düzeltmeyi nedenin doğduğu yerde yap. İlgisiz temizlik ve yeniden yazma ekleme, projenin mevcut yapısını koru. Ortak kullanılan bir fonksiyonu değiştiriyorsan onu çağıran yerleri bul, testlerini 5. aşamada çalıştır.

Aynı hatalı kalıbı projenin geri kalanında ara. Bulduklarını bildir, kapsam dışındakileri sormadan değiştirme.

Düzeltme tutmazsa üstüne yama ekleme. Kopyaya dön, yeni gözlemi kanıta ekle ve 2. aşamaya dön.

## 5. Doğrula

1. İlk hata senaryosunu aynı koşullarda tekrar çalıştır.
2. İlgili testleri ve derlemeyi çalıştır.
3. Düzeltmenin kendisini sına. 4. aşamadaki listeden başarısız testin kapsamadığı en az bir koşulu dene: ikinci çağrı, araya zaman girmesi, sınır değeri ya da başka bir çağıran. Eklediğin değerin ne zaman hesaplandığına bak: program başlarken bir kez mi, her çağrıda mı?
4. Uygunsa bu hatayı yakalayan bir test ekle. Testin düzeltme olmadan başarısız olduğunu gör.
5. Geçici logları ve deneme kodunu temizle.
6. Değişikliklerin tam farkını (diff) oku, yalnızca gereken değişikliklerin kaldığından emin ol.
7. İşin sonunda aldığın kopyaları sil.

Çalıştıramadığın bir testi geçmiş gibi gösterme. Neyin neden doğrulanamadığını söyle.

## Durma işaretleri

Araştırma sırasında şunlardan birini yapmak üzereysen 2. aşamaya dön. İlk ikisi ile uyarı susturma hızlı düzeltmede de yasak:

- Nedenini bilmeden hatayı yakalayıp yutan kod, null kontrolü, bekleme süresi ya da yeniden deneme eklemek
- Testi geçsin diye değiştirmek, atlamak, silmek ya da süre sınırını yükseltmek
- Düzeltmeyi yalnızca başarısız test artık geçtiği için doğru saymak
- Tutmayan düzeltmenin üstüne ikinci bir düzeltme eklemek
- Uyarıyı veya hatayı susturmak
- "Muhtemelen budur" diyerek kalıcı kod yazmak
- Paketleri ya da önbelleği sıfırlayıp nedeni aramadan konuyu kapatmak

## Neden kanıtlanamazsa

Bunu açıkça söyle. Elediğin nedenleri, kalan en güçlü olasılığı ve onu kanıtlamak için gereken bilgiyi yaz. Sistem kullanılamaz durumdaysa geçici bir çözüm önerebilirsin. Geçici olduğunu belirt, onay al ve araştırmayı açık bırak.

## Rapor

Kullanıcının yazdığı dilde yaz, başlıkları da o dile çevir. Hızlı düzeltme tuttuysa yeni kod ve birkaç cümle yeter. Araştırma yaptıysan aşağıdaki başlıkları kullan, hızlı düzeltmenin neden tutmadığını da kanıta yaz. Dosya, satır, log ve test sonucu uydurma.

- **Hata:** Ne oluyordu, hangi koşulda?
- **Kök neden:** Dosya ve satırıyla
- **Kanıt:** Nedeni gösteren deney ve sonucu, varsa çürütülen hipotezler
- **Çözüm:** Değişen dosyalar
- **Doğrulama:** Çalıştırılan komutlar ve gerçek sonuçları
- **Kalan risk:** Varsa denenemeyen ya da belirsiz kalan noktalar
