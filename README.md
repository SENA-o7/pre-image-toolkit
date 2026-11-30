pre-image-toolkit

Bu paket, NovaVision platformu için hazırlanmış bir görüntü ön işleme paketidir. Paketin adı ImageToolkit, türü component. İçinde dört ayrı executor var: Blur, ImageComparison, Resize ve EdgeDetection. Hepsi OpenCV ile çalışıyor, ekran kartı gerektirmiyor.

Görevin şartları nasıl karşılandı

Görev en az iki executor istiyordu. Bu pakette dört executor var.

Birinci executor'ın 1 girişi ve 1 çıkışı olmalıydı. Blur executor'ı bir görüntü alıyor ve bir görüntü veriyor.

İkinci executor'ın 2 girişi ve 2 çıkışı olmalıydı. ImageComparison executor'ı iki görüntü alıyor. Çıkış olarak bir fark görüntüsü ve bir fark puanı veriyor.

Her executor'ın ayarlarında en az bir dependentDropdown olmalıydı ve bu listede en az iki seçenek bulunmalıydı. Dört executor'ın her birinde iki seçenekli bir dependentDropdown var.

Her seçenek iki farklı tipte alana bağlı olmalıydı. Her seçenek açıldığında altında iki alan görünüyor. Biri elle sayı yazılan bir kutu (textInput), diğeri listeden seçim yapılan bir alan (option).

Executor'lar
Blur

Görüntüyü bulanıklaştırır ve gürültüyü azaltır. Bir görüntü alır, bir görüntü verir.

Gaussian seçilirse her piksel, çevresindeki piksellerin ağırlıklı ortalamasıyla değiştirilir. Sonuç yumuşak ve doğal bir bulanıklıktır. Bu seçenekte kernel boyutu yazılır ve kenarların nasıl doldurulacağı listeden seçilir.

Median seçilirse her piksel, çevresindeki piksellerin ortanca değeriyle değiştirilir. Görüntüdeki rastgele beyaz ve siyah noktaları temizlemekte iyidir. Bu seçenekte kernel boyutu yazılır ve görüntünün renkli kalıp kalmayacağı seçilir.

Kernel boyutu, her pikselin çevresinde bakılan alanın büyüklüğüdür. Sayı büyüdükçe görüntü daha çok bulanıklaşır. Çift bir sayı girilirse bir üstündeki tek sayıya yuvarlanır.

ImageComparison

İki görüntü arasında neyin değiştiğini bulur. İki görüntü alır, bir fark görüntüsü ve bir fark puanı verir. İki görüntünün boyutu farklıysa ikincisi birincinin boyutuna getirilir.

Absolute seçilirse iki görüntünün pikselleri arasındaki fark hesaplanır. Fark, belirlenen eşik değerinden büyükse o piksel değişmiş sayılır ve seçilen renge boyanır. Puan, görüntünün yüzde kaçının değiştiğini gösterir. Bu seçenekte eşik değeri yazılır ve boyama rengi seçilir.

Squared seçilirse piksellerin farkının karesi alınır. Böylece büyük farklar daha çok öne çıkar. Puan, bu karelerin ortalamasıdır. Bu seçenekte fark haritasını parlatmak için bir çarpan yazılır ve haritanın normalize edilip edilmeyeceği seçilir.

Resize

Görüntünün boyutunu değiştirir. Bir görüntü alır, bir görüntü verir.

Scale seçilirse görüntünün eni ve boyu yazılan çarpanla çarpılır. Örneğin 0.5 görüntüyü yarıya indirir. Bu seçenekte çarpan yazılır ve yeni piksellerin nasıl hesaplanacağı listeden seçilir.

Fixed seçilirse görüntünün genişliği piksel olarak yazılır. En-boy oranı korunsun seçilirse yükseklik buna göre otomatik hesaplanır. Korunmasın seçilirse yükseklik değişmez.

EdgeDetection

Görüntüdeki kenarları, yani parlaklığın aniden değiştiği yerleri bulur. Bir görüntü alır, bir kenar görüntüsü ve kenar yoğunluğu verir. Kenar yoğunluğu, görüntünün yüzde kaçının kenar olduğunu gösterir.

Canny seçilirse ince ve temiz kenar çizgileri çıkar. Bu seçenekte alt eşik değeri yazılır, üst eşik bunun üç katı alınır. Ayrıca daha hassas bir hesaplama yönteminin (L2 Gradient) kullanılıp kullanılmayacağı seçilir.

Sobel seçilirse parlaklık değişimi yatay, dikey ya da iki yönde birden ölçülür. Bu seçenekte kernel boyutu yazılır ve yön listeden seçilir.

Ayarlar nasıl kuruldu

Ayar panelinin tarifi src/models/PackageModel.py dosyasında. Platform bu dosyayı okuyarak her executor'ın giriş ve çıkış uçlarını ve ayar panelini kendisi çiziyor.

Ayarlar üç katman hâlinde kuruldu. En içte alanlar var. Alan, kullanıcının değer yazdığı ya da seçtiği yerdir. Onun bir üstünde seçenekler var. Seçenek, açılır listedeki bir şıktır ve seçildiğinde hangi alanların görüneceğini içinde taşır. En dışta da açılır listenin kendisi var. Liste, seçenekleri bir araya toplar ve seçime göre altındaki alanları değiştirir.

Her executor; giriş, çıkış, ayarlar, gelen istek ve geri dönen cevap olarak ayrıca tanımlandı. Dört executor da en sonda Task adlı bir açılır listede birleştirildi. Kullanıcı paketi akışa eklediğinde hangi executor'ın çalışacağını bu listeden seçiyor.

Dosyalar

src/executors klasöründe her executor'ın kodu ayrı bir dosyada duruyor: Blur.py, ImageComparison.py, Resize.py ve EdgeDetection.py.

src/models/PackageModel.py dosyasında giriş, çıkış, ayar ve executor tanımları var.

src/utils/response.py dosyası, her executor'ın sonucunu platformun beklediği cevap biçimine getiriyor.

Bir executor nasıl çalışıyor

Kullanıcı NovaVision Suite'te executor'ı ve ayarlarını seçer. Platform, PackageModel'e uygun bir istek oluşturup executor'a gönderir. Executor bu isteği okur ve ayarları isimleriyle alır. Görüntüyü alıp OpenCV ile işler, sonucu kaydeder ve cevabı geri gönderir. Platform da sonucu akıştaki bir sonraki adıma iletir.

Kaynaklar

Paketin yapısı NovaVision'ın resmi örnekleri izlenerek hazırlandı:

https://github.com/novavision-ai/pre-thresholding
https://github.com/novavision-ai/cap-face-recognition