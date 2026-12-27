---
name: kok-neden
description: 'Hata düzeltme isteği, çökme, yanlış sonuç, başarısız test ya da derleme, regresyon, "çalışmıyor", "şunu düzelt" veya "fix this" geldiğinde kod değiştirmeden önce kullan: kök nedeni deneyle kanıtla, sonra kaynağında düzelt.'
license: MIT
---

# Kök neden analizi

Kök neden kanıtlanmadan kalıcı kod değişikliği yapma. Tahminle yapılan düzeltme belirtiyi gizler, hata başka yerden geri gelir ve asıl nedeni bulmak zorlaşır.

Kök neden, ortadan kaldırıldığında hatanın oluşmadığı kaynaktır. Hatanın göründüğü satır çoğu zaman yalnızca sonucun ortaya çıktığı yerdir.

Okuma, log toplama, geçici log satırı ve geri alınabilir teşhis deneyleri araştırma sırasında serbesttir.

## Araştırmanın boyu

Yazım hatası ya da eksik import gibi nedeni doğrudan görünen hatalarda aşamaları bir iki cümlede geç: neden, kanıt, düzeltme, doğrulama. Kanıt yine gerekir, tablo ve uzun rapor gerekmez.

Nedeni belirsiz, ara sıra görülen ya da birden fazla parçayı ilgilendiren hatalarda aşamaların tamamını uygula.

## 1. Araştır

1. Beklenen ve gerçekleşen davranışı birer cümleyle yaz.
2. Hata mesajını, stack trace'i ve ilgili logu baştan sona oku. İlk hatayı, onun yol açtığı sonraki hatalardan ayır.
3. Sürüm kontrolünün durumuna ve son değişikliklere bak. Kullanıcının kaydedilmemiş çalışması varsa ona dokunma.
4. İlgili kodu, testleri ve yapılandırmayı incele.
5. Hatayı en az adımla yeniden üret. Mümkünse başarısız olan bir teste çevir.

Bir komutu çalıştırmadan önce etkisini düşün. Test ya da betik gerçek veritabanına veya dış servise yazıyorsa çalıştırma, önce sor.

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

Deneyde her seferinde tek değişkeni değiştir. Hipotez çürürse onu bırak ve deneme değişikliğini geri al.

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

Düzeltme tutmazsa üstüne yama ekleme. Değişikliğini geri al, yeni gözlemi kanıta ekle ve 2. aşamaya dön.

## 5. Doğrula

1. İlk hata senaryosunu aynı koşullarda tekrar çalıştır.
2. İlgili testleri ve derlemeyi çalıştır.
3. Düzeltmenin kendisini sına. 4. aşamadaki listeden başarısız testin kapsamadığı en az bir koşulu dene: ikinci çağrı, araya zaman girmesi, sınır değeri ya da başka bir çağıran. Eklediğin değerin ne zaman hesaplandığına bak: modül yüklenirken bir kez mi, her çağrıda mı?
4. Uygunsa bu hatayı yakalayan bir test ekle. Testin düzeltme olmadan başarısız olduğunu gör.
5. Geçici logları ve deneme kodunu temizle.
6. Değişikliklerin tam farkını (diff) oku, yalnızca gereken değişikliklerin kaldığından emin ol.

Çalıştıramadığın bir testi geçmiş gibi gösterme. Neyin neden doğrulanamadığını söyle.

## Durma işaretleri

Şunlardan birini yapmak üzereysen 2. aşamaya dön:

- Nedenini bilmeden `try/catch`, null kontrolü, bekleme süresi ya da yeniden deneme eklemek
- Testi geçsin diye değiştirmek, atlamak, silmek ya da süre sınırını yükseltmek
- Düzeltmeyi yalnızca başarısız test artık geçtiği için doğru saymak
- Tutmayan düzeltmenin üstüne ikinci bir düzeltme eklemek
- Uyarıyı veya hatayı susturmak
- "Muhtemelen budur" diyerek kalıcı kod yazmak
- Paketleri ya da önbelleği sıfırlayıp nedeni aramadan konuyu kapatmak

## Neden kanıtlanamazsa

Bunu açıkça söyle. Elediğin nedenleri, kalan en güçlü olasılığı ve onu kanıtlamak için gereken bilgiyi yaz. Sistem kullanılamaz durumdaysa geçici bir çözüm önerebilirsin. Geçici olduğunu belirt, onay al ve araştırmayı açık bırak.

## Rapor

Kullanıcının yazdığı dilde yaz, başlıkları da o dile çevir. Boyunu hatanın boyuna göre ayarla. Dosya, satır, log ve test sonucu uydurma.

- **Hata:** Ne oluyordu, hangi koşulda?
- **Kök neden:** Dosya ve satırıyla
- **Kanıt:** Nedeni gösteren deney ve sonucu, varsa çürütülen hipotezler
- **Çözüm:** Değişen dosyalar
- **Doğrulama:** Çalıştırılan komutlar ve gerçek sonuçları
- **Kalan risk:** Varsa denenemeyen ya da belirsiz kalan noktalar
