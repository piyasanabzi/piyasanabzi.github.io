ARTS += [
("mevduat-faizi-nasil-hesaplanir","Mevduat faizi nasıl hesaplanır? Net getiri ve stopaj","Vadeli mevduatta brüt ve net faiz nasıl hesaplanır, stopaj nedir, vade ve gün sayısı getiriyi nasıl etkiler? Örnek hesaplarla anlatım.","2026-12-05"),
("yatirim-dolandiriciligi-nasil-anlasilir","Yatırım dolandırıcılığı nasıl anlaşılır?","Garantili kazanç vaadi, sahte yatırım siteleri, sosyal medya grupları ve ünlü isimli reklamlar: yatırım dolandırıcılığının işaretleri ve korunma yolları.","2026-12-05"),
("fiyat-grafigi-nasil-okunur","Fiyat grafiği nasıl okunur? Altın ve döviz grafikleri","Altın, dolar ve bitcoin grafiklerinde zaman aralığı, eksenler, yüzde değişim ve hafta sonu boşlukları nasıl yorumlanır? Yeni başlayanlar için rehber.","2026-12-05"),
]

A["mevduat-faizi-nasil-hesaplanir"]="""
<p><b>Kısa cevap:</b> Vadeli mevduatın brüt faizi <b>anapara × yıllık faiz oranı × gün sayısı ÷ 365</b> ile hesaplanır. Bu tutardan stopaj (gelir vergisi kesintisi) düşüldüğünde eline geçecek net faizi bulursun.</p>
<h2>Formül</h2>
<div class="box"><b>Brüt faiz = Anapara × Yıllık faiz oranı × Gün ÷ 365</b><br><b>Net faiz = Brüt faiz × (1 − Stopaj oranı)</b></div>
<p>Bankaların ilan ettiği faiz oranları yıllıktır. Ama mevduat genellikle 32 gün, 46 gün ya da 92 gün gibi daha kısa vadelerle açılır. Bu yüzden yıllık oran, vadenin gün sayısına göre orantılanır.</p>
<h2>Örnek hesap</h2>
<p>Aşağıdaki oranlar tamamen örnektir, güncel değildir:</p>
<ul>
<li>Anapara: 100.000 TL</li>
<li>Yıllık faiz oranı: yüzde 40</li>
<li>Vade: 32 gün</li>
<li>Stopaj oranı: yüzde 15 (örnek)</li>
</ul>
<p>Brüt faiz: 100.000 × 0,40 × 32 ÷ 365 ≈ <b>3.507 TL</b><br>Stopaj: 3.507 × 0,15 ≈ 526 TL<br>Net faiz: 3.507 − 526 ≈ <b>2.981 TL</b></p>
<p>Vade sonunda hesabında yaklaşık 102.981 TL olur.</p>
<h2>Stopaj nedir?</h2>
<p>Stopaj, faiz gelirinden kaynakta kesilen gelir vergisidir. Banka bu vergiyi senin adına keser ve devlete öder; sana net tutarı yatırır. Stopaj oranları vadeye ve döneme göre farklı olabilir ve zaman zaman değiştirilir. Güncel oranı bankanın mevduat ekranında ya da hesap açma sırasında gösterilen net getiri bilgisinde görebilirsin. Çoğu banka uygulaması, vade sonunda eline geçecek net tutarı hesap açmadan önce gösterir.</p>
<h2>Vadeyi yenilemek ve bileşik getiri</h2>
<p>Vade sonunda faizi çekmeden anaparaya ekleyerek yeni bir vade açarsan, bir sonraki dönemde faizin faizini de kazanırsın. Buna <b>bileşik getiri</b> denir. Kısa vadelerle bir yıl boyunca sürekli yenilenen bir mevduatın yıllık toplam getirisi, ilan edilen yıllık orandan biraz daha yüksek olabilir. Ancak her yenilemede faiz oranı o günkü koşullara göre değişebilir; yani bir yıl sonraki toplam getiri baştan kesin olarak bilinemez.</p>
<h2>Faizi etkileyen etkenler</h2>
<ul>
<li><b>Politika faizi:</b> TCMB'nin faiz kararları, bankaların mevduat faizlerini zamanla etkiler. Ayrıntılar için <a href="/rehber/tcmb-faiz-karari-nedir.html">TCMB faiz kararı nedir</a> yazımıza bakabilirsin.</li>
<li><b>Tutar:</b> Bazı bankalar yüksek tutarlara daha yüksek oran verir.</li>
<li><b>Yeni para:</b> Bankaya yeni gelen paraya, mevcut paraya göre daha yüksek oran uygulanan kampanyalar olabilir.</li>
<li><b>Vade:</b> Farklı vadelerde farklı oranlar uygulanabilir.</li>
</ul>
<h2>Net getiri enflasyonu geçiyor mu?</h2>
<p>Mevduattan elde edilen net getiri, aynı dönemdeki enflasyonla karşılaştırılmadan tam anlamıyla değerlendirilemez. Net getiri enflasyonun altında kalırsa, paran rakam olarak artsa bile satın alma gücün azalır. Bu kavramı <a href="/rehber/enflasyon-nedir.html">enflasyon nedir</a> yazımızda reel getiri başlığı altında anlattık.</p>
<h2>Mevduat güvencesi</h2>
<p>Türkiye'de bankalardaki mevduat, Tasarruf Mevduatı Sigorta Fonu (TMSF) güvencesi altındadır. Bu güvence her bankada, her kişi için belirli bir limite kadar geçerlidir ve limit her yıl güncellenir. Güncel limiti TMSF'nin internet sitesinden öğrenebilirsin. Güvencenin altın hesaplarını da kapsadığını <a href="/rehber/altin-hesabi-mi-fiziki-altin-mi.html">altın hesabı mı, fiziki altın mı</a> yazımızda anlattık.</p>
<h2>Sık sorulan sorular</h2>
<p><b>Vadeyi bozarsam ne olur?</b><br>Vadeli hesabı vade dolmadan kapatırsan, genellikle o döneme ait faizi alamazsın; yalnızca anaparayı geri alırsın. Bazı bankalar kısmi çekim ya da farklı koşullar sunabilir.</p>
<p><b>Katılım bankalarında da aynı hesap mı geçerli?</b><br>Katılım bankaları faiz yerine kâr payı verir. Kâr payı oranı vade başında kesin değildir; dönem sonunda bankanın elde ettiği kâra göre belirlenir. Bu yüzden hesaplama yöntemi farklıdır.</p>
""" + CTA + """<p class="note">Bu yazı genel bilgilendirme amaçlıdır, yatırım tavsiyesi değildir. Örnekteki faiz ve stopaj oranları güncel değildir.</p>"""

A["yatirim-dolandiriciligi-nasil-anlasilir"]="""
<p><b>Kısa cevap:</b> "Garantili" ya da "risksiz" yüksek kazanç vaadi, acele ettirme, yetki belgesi olmayan kurumlar ve sosyal medya üzerinden gelen yatırım teklifleri, dolandırıcılığın en yaygın işaretleridir. Yatırım yapmadan önce kurumun Sermaye Piyasası Kurulu (SPK) tarafından yetkilendirilip yetkilendirilmediğini kontrol etmek gerekir.</p>
<h2>En sık görülen işaretler</h2>
<ul>
<li><b>Garantili kazanç:</b> Gerçek yatırımlarda kazanç garanti edilemez. "Ayda yüzde 20 kesin kazanç" gibi vaatler en belirgin uyarı işaretidir.</li>
<li><b>Acele ettirme:</b> "Bu fırsat sadece bugün", "son 3 kişi kaldı" gibi baskılar, düşünmeden karar vermeni sağlamak için kullanılır.</li>
<li><b>Gizlilik isteği:</b> "Kimseye söyleme, bu özel bir fırsat" gibi ifadeler, başkalarına danışmanı engellemeye yöneliktir.</li>
<li><b>Kişisel hesaba para gönderme:</b> Lisanslı kurumlar yatırım için bir şahsın hesabına para istemez.</li>
<li><b>Para çekmenin zorlaşması:</b> Kazancını çekmek istediğinde "önce vergi", "önce komisyon" gibi bahanelerle ek para istenmesi.</li>
<li><b>Uzaktan erişim uygulaması kurdurma:</b> "Hesabını birlikte açalım" diyerek telefonuna ya da bilgisayarına uzaktan kontrol uygulaması yüklenmesini istemek.</li>
</ul>
<h2>Yaygın dolandırıcılık yöntemleri</h2>
<p><b>Sahte yatırım siteleri ve uygulamalar:</b> Gerçek bir aracı kurumun ya da borsanın görünümünü taklit eden siteler ve uygulamalar kurulur. Ekranda kazancın artıyormuş gibi gösterilir, ama yatırılan para aslında hiçbir piyasaya gitmez.</p>
<p><b>Sosyal medya ve mesajlaşma grupları:</b> "Hisse tavsiye grubu", "kripto sinyal grubu" gibi adlarla kurulan gruplarda önce küçük kazançlar gösterilir, ardından büyük tutarlar istenir. Bazı gruplarda ise belirli bir hissenin fiyatı yapay olarak şişirilir ve grup üyelerine yüksek fiyattan satılır.</p>
<p><b>Ünlü isimli reklamlar:</b> Tanınmış iş insanlarının, sanatçıların ya da gazetecilerin fotoğrafları izinsiz kullanılarak "şu platformla zengin oldum" türünden sahte reklamlar ve haberler hazırlanır.</p>
<p><b>Saadet zinciri (Ponzi):</b> Yeni katılanların parası, eski katılanlara "kazanç" olarak ödenir. Sistem yeni para geldikçe ayakta kalır, yeni katılım durduğunda çöker ve çoğu kişi parasını kaybeder.</p>
<p><b>Romantik dolandırıcılık:</b> İnternette tanışılan ve güven kazanan bir kişi, bir süre sonra "birlikte yatırım yapalım" diyerek sahte bir platforma yönlendirir.</p>
<p><b>Ucuz altın ve döviz teklifleri:</b> Piyasa fiyatının altında altın ya da döviz satma vaadiyle önceden para toplanır ve ürün hiç teslim edilmez. Sahte altın konusunu <a href="/rehber/sahte-altin-nasil-anlasilir.html">sahte altın nasıl anlaşılır</a> yazımızda anlattık.</p>
<h2>Bir kurumun yetkili olup olmadığını nasıl kontrol edersin?</h2>
<p>Türkiye'de hisse senedi, forex, vadeli işlem ve benzeri sermaye piyasası işlemlerine aracılık edebilmek için SPK'dan yetki almak gerekir. Kripto varlık hizmet sağlayıcıları da yasal düzenlemeler kapsamında SPK'nın denetimine tabidir. SPK, yetkili kuruluşların listesini ve hakkında uyarı ya da erişim engeli kararı verilen siteleri kendi internet sitesinde yayımlar. Bir kuruma para göndermeden önce bu listeleri kontrol etmek, en basit ve en etkili korunma yoludur.</p>
<p>Kontrol ederken kurumun tam unvanına ve internet adresine dikkat et. Dolandırıcılar, gerçek kurumların adlarına çok benzeyen adlar ve adresler kullanabilir.</p>
<h2>Kendini korumak için</h2>
<ul>
<li>Tanımadığın kişilerden gelen yatırım tekliflerine itibar etme.</li>
<li>Uygulamaları yalnızca resmî uygulama mağazalarından ve kurumun kendi sitesindeki bağlantıdan indir.</li>
<li>Şifreni, doğrulama kodlarını ve kripto cüzdan kurtarma kelimelerini kimseyle paylaşma.</li>
<li>Telefonuna ya da bilgisayarına başkasının uzaktan erişmesine izin verme.</li>
<li>Bir yatırım kararını vermeden önce güvendiğin biriyle konuş ve acele etme.</li>
<li>Kaybetmeyi göze alamayacağın parayla yatırım yapma.</li>
</ul>
<h2>Dolandırıldığını düşünüyorsan</h2>
<p>Hemen bankanı ara ve durumu bildir; bazı durumlarda işlemin durdurulması mümkün olabilir. Ardından en yakın polis ya da jandarma birimine veya Cumhuriyet Başsavcılığı'na başvurarak şikâyette bulunabilirsin. Yazışmaların, ödeme dekontlarının ve sitenin ekran görüntülerinin saklanması, sürecin ilerlemesine yardımcı olur. Ayrıca SPK'ya da bildirimde bulunabilirsin.</p>
<p>"Paranı geri alırız" diyerek ücret isteyen kişilere karşı da dikkatli ol. Dolandırılan kişileri ikinci kez hedef alan bu tür teklifler de yaygın bir dolandırıcılık yöntemidir.</p>
""" + """<p class="note">Bu yazı genel bilgilendirme amaçlıdır ve hukuki danışmanlık yerine geçmez. Yasal düzenlemeler değişebilir; güncel bilgi için SPK'nın resmî açıklamalarını takip edebilirsin.</p>"""

A["fiyat-grafigi-nasil-okunur"]="""
<p><b>Kısa cevap:</b> Bir fiyat grafiği, yatay eksende zamanı, dikey eksende fiyatı gösterir. Grafiği doğru okumak için önce hangi zaman aralığına baktığını, dikey eksenin hangi değerlerden başladığını ve değişimin yüzde olarak ne kadar olduğunu kontrol etmen gerekir.</p>
<h2>Eksenleri tanımak</h2>
<p><b>Yatay eksen (zaman):</b> Grafiğin hangi dönemi kapsadığını gösterir. Piyasa Nabzı'nda ons altın için son 24 saat, dolar, euro ve bitcoin için son 7 gün gösterilir. Aynı fiyat hareketi, farklı zaman aralıklarında çok farklı görünebilir.</p>
<p><b>Dikey eksen (fiyat):</b> Fiyat seviyelerini gösterir. Çoğu fiyat grafiğinde dikey eksen sıfırdan başlamaz; grafiğin o dönemdeki en düşük ve en yüksek fiyata göre ölçeklenir. Bu, küçük hareketlerin daha görünür olmasını sağlar, ama aynı zamanda küçük bir değişimi çok büyükmüş gibi gösterebilir.</p>
<h2>Yüzde değişime bakmak</h2>
<p>Grafikteki çizginin dik bir şekilde yükselmesi ya da düşmesi, mutlaka büyük bir değişim olduğu anlamına gelmez. Örneğin ons altının bir gün içinde yüzde 0,5 değişmesi, ölçeklenmiş bir grafikte çok sert bir hareket gibi görünebilir. Bu yüzden grafiğe bakarken her zaman değişimin yüzde olarak ne kadar olduğunu da kontrol etmek gerekir. Ana sayfamızdaki fiyat kartlarında günlük değişim yüzde olarak gösterilir.</p>
<p>Farklı varlıkları karşılaştırırken de yüzde değişim kullanılır. Bitcoin'in bir günde yüzde 5 değişmesi olağan sayılabilirken, dolar/TL için aynı oran çok büyük bir harekettir. Her varlığın kendine özgü bir oynaklık düzeyi vardır.</p>
<h2>Zaman aralığının etkisi</h2>
<p>Kısa zaman aralıklı grafikler (örneğin 24 saatlik) gün içindeki dalgalanmaları gösterir. Bu dalgalanmaların çoğu, uzun vadeli yön hakkında pek bir şey söylemez. Daha uzun aralıklı grafikler ise genel eğilimi görmeye yardım eder. Bir fiyatın "yükselişte" ya da "düşüşte" olduğunu söylemeden önce, birden fazla zaman aralığına bakmak daha sağlıklı bir değerlendirme sağlar.</p>
<p>Daha uzun dönemli karşılaştırmalar için <a href="/gecmis-yatirim.html">geçmiş yatırım hesaplayıcımız</a>, 2005'ten bu yana aylık verilerle altın, dolar, euro ve bitcoinin değişimini görmeni sağlar.</p>
<h2>Hafta sonu ve tatil boşlukları</h2>
<p>Altın ve döviz piyasaları hafta sonu kapalı olduğu için, haftalık grafiklerde cuma akşamından pazartesi sabahına kadar fiyat neredeyse düz bir çizgi olarak görünür. Pazartesi açılışta fiyat cuma kapanışından farklı başlarsa grafikte bir sıçrama ya da boşluk oluşur. Bu durum bir hata değil, piyasaların işleyişinin doğal bir sonucudur. Ayrıntılar için <a href="/rehber/altin-fiyati-hafta-sonu.html">altın fiyatı hafta sonu neden değişmez</a> yazımıza bakabilirsin. Bitcoin ise hafta sonu da işlem gördüğü için grafiğinde bu tür boşluklar görülmez.</p>
<h2>Ani sıçramaları yorumlamak</h2>
<p>Grafikte kısa sürede oluşan sert hareketler çoğunlukla önemli bir veri ya da haberle ilgilidir. ABD enflasyon ve istihdam verileri, Fed ve TCMB faiz kararları bu tür hareketlerin en yaygın nedenleridir. Sert bir hareketin nedenini anlamak için o saatte açıklanan verilere bakmak işe yarar. Önemli tarihleri <a href="/ekonomi-takvimi.html">ekonomi takvimi</a> sayfamızda bulabilirsin.</p>
<h2>Grafikler geleceği gösterir mi?</h2>
<p>Hayır. Grafikler yalnızca geçmişte ne olduğunu gösterir. Bazı yatırımcılar geçmiş fiyat hareketlerinden gelecekle ilgili ipuçları çıkarmaya çalışır; buna teknik analiz denir. Ancak hiçbir grafik yöntemi fiyatların nereye gideceğini kesin olarak söyleyemez. Sosyal medyada "grafik kesin yükselişi gösteriyor" gibi iddialara karşı dikkatli olmak gerekir.</p>
<h2>Kısa kontrol listesi</h2>
<ul>
<li>Grafik hangi zaman aralığını gösteriyor?</li>
<li>Dikey eksen hangi değerlerden başlıyor?</li>
<li>Değişim yüzde olarak ne kadar?</li>
<li>Grafikteki sıçrama hafta sonu boşluğu ya da bir veri açıklamasıyla mı ilgili?</li>
<li>Daha uzun bir zaman aralığında tablo nasıl görünüyor?</li>
</ul>
""" + CTA + """<p class="note">Bu yazı genel bilgilendirme amaçlıdır, yatırım tavsiyesi değildir.</p>"""
