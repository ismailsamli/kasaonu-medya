# Kasa Önü karakterleri (2 Ara 2026)
- Ana karakter: siyah kazaklı, kot pantolonlu çocuk (İsmail'in oğlunun çizgi film hali). Pozlar: pozlar/ana_*.png, tam boy: tam_ana00.png
- Bilim adamı: aynı çocuk, kırmızı yuvarlak gözlük, beyaz önlük, yeşil deney şişesi. Araştırma/deney anlatılan kısımlarda çıkar. Pozlar: pozlar/bil_*.png, tam boy: tam_bil00.png
- Pozlar İsmail'in gönderdiği çizimlerden kesildi; uret/spr.py ile videoya gömülüyor (giriş zıplaması, nefes, sese göre hafif hareket).
- ELEMAN (kodla çizilen bakkal) artık kullanılmıyor.

## 2 Ara düzeltme (İsmail'in geri bildirimi)
- Sürekli poz değiştirme ve zıplatma YOK. Ana karakter tek pozda (sayfadaki önden duran hal, host_ana.png) sabit durur.
- Ağzı sese göre açılıp kapanır (4 ağız şekli), arada göz kırpar, çok hafif nefes alır. Kod: spr.py host()/HOST().
- Bilim adamı sadece araştırma kısmında bir kez girer ve sabit durur.

## İskelet (rig) — 2 Ara akşam
- Ana karakter parçalara ayrıldı: kafa, gövde, iki bacak (çizimden kesildi, rig_*.png), kollar kodla çizildi (dirsekli, 5 el şekli).
- Yapabildikleri: sese göre ağız, göz kırpma, konuşurken hafif baş sallama, yürüme (bacak/kol salınımı, yön çevirme), jestler: rest, anlat, acik, goster, bas (başparmak), yukari, dusun.
- Kural: jest anlamlı yerde değişir (bir şeyi gösterirken goster, soru sorarken acik). Bilim adamı sadece deney/araştırma cümlelerinde, ilgili bir kartla çıkar.
- Kod: uret/rig.py (RIG fonksiyonu), kesme: karakter/rig_kes.py

## 2 Ara akşam KARAR: Ana karakter = bilim adamı (kırmızı gözlüklü, beyaz önlüklü). Siyah kazaklı iptal.
- Parça kesme yok: tek parça çizim, iskelet ağırlıklı örgüyle (WebGL) bükülüyor. Kod: uret/skin.py (SKIN fonksiyonu), örgü: karakter/bil/yap.py
- Eller el sayfasından (6 el), ağız sese göre, göz kırpma, bakış yönü, jestler: rest, anlat, acik, goster, gosterL, bas, salla, yumruk, dusun
- Yürüme henüz yok (yan poz çizimi gerekirse istenecek).
