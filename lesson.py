"""
#example

print("Python is so easy")
sayi = input()
if int(sayi)>2:
    print("Seni sikerim ha")

#variable
x= str(7) # x is of type string
y= int(7) # y is of type int
z = float(7) #z is of type float
print(x)
print(y)
print(z)
#variable get the type
function_name = type(x)
print(type(x))
print(type(y))
print(type(z))
print(function_name)
#değişkenlerde büyük küçük harfler önem Arz eder.
a,b,c = "banana","apple","grape"
print(a)
print(b)
print(c)
#output variables
d=e=c="red"
print(d,e,c) #kelimeleri/sayıları yan yana boşluklu yazmaya yarar.
print(d+e+c) #sayıları toplar/kelimeleri birleştirir.
########################
#Burayı incele.
text ="marvellous"
def myFunction():
    global text #burda başa global yazmak bu local text'i artık her yerde bu local içindeki tanımıyla kullabilme yetkisi verir.
    text="fantastic"
    print("Python is "+ text)
myFunction()
print("Python is "+text)
########################
#VERİ TÜRLERİ#
comp=2j #karmaşık sayılar için kullanılır.
weight=84.15 #float data type
print("kilo:"+str(weight)+" karmaşık sayı:"+str(comp))
####
myList=["Apple","Grape","Cherry","Watermelon","Lemon","Banana"] #list data type
myTuple=("Red","Blue","white","black","pink","orange") #tuple data type
myRange=range(7) #range data type
print(type(myTuple))
print(myTuple)
print(type(myRange))
print(*myRange)
myDict={"name":"Fehmi","age":34} #dict data type(Önemli yer DİKKAT!)
print(type(myDict))
print(*myDict) # * bunu kullanmadığında değer gelir.anahtar-değer olayı
mySet={"Apple","Grape","Cherry","Watermelon","Lemon","Banana"}
myFrozen=frozenset({"Red","Blue","white","black","pink","orange"})
myBool=True # bool data type
print(type(myBool))
print(myBool)
x=None #null none type
print(type(x))
print(x)
import sys
print(sys.getsizeof(x))

#---------------
w=5 
s=15.47 
f=2j
print("int:",w,"\nfloat:",y,"\ncomplex:",z) #burda \n alt satıra geçmeye yarıyor.
#---------------
"""
"""
import random
random.seed(5) #burda random modülünün hep bir değer üzerinden sabit random sayıları çıkarması için seed isimli aracı kullanıyoz.
print(random.random()) #0-1 arasında ondalıklı bir sayı üretir.
state=random.getstate() #burda kullanıcının saatine göre bir random sayı seedi alınır(o yüzden getstate)
print(random.random())
print(random.random())
random.setstate(state) #burda alınan random sayı seedi tekrar kullanılır ve bir daha "print(random.random())" kullanılırsa baştaki ile aynı sayılar çıkar.
print(random.random())
print(random.getrandbits(8)) #burda 8 bayt boyutunda bir sayı üretir sana.
print(random.randrange(1,10)) #burda 1dahil 10dahil değil!!! aradaki sayılardan bir tanesini rastgele üretir.
print(random.randrange(1,10,3)) #üstteki satırla aynı mantık tek fark 3er 3er artar.
print(random.randint(1,10)) #burda 1dahil 10dahildir!!! aradaki sayılardan bir tanesini rastgele üretir.
"""
"""
#---------------
myList=["black","white","orange","purple","blue","green"]
print(random.choice(myList)) #liste içinden rastgele seçim yapar.
print(random.choices(myList,weights=[10,1,1,2,3,2],k=19)) #burda da liste içinden hangisinden kaçtane seçileceği ve toplam hepsinden kaç tane seçileceği belirleniyor.
random.shuffle(myList) #burda da listedekileri rastgele sıralar
print(myList)
print(random.sample(myList,k=2)) #sample liste içinden rastgele kelime seçmeye yarar.k=2 de listeden rastgele 2 tane seç demek
print(random.uniform(30,70)) #iki sayı arası rastgele ondalıklı sayı üretir.
print(random.triangular(30,70,69)) #30-70 arasında 70e daha yakın sayı üretmesi için 69 yazıldı.üsttekiyle tek farkı bu.
#---------------(Random kütüphanesi bitti.)
"""
"""
#string veri türü:
text="Hello, Python!"
print(text[13]) #text içindeki 13.harfi yazdırır ve H harfi 0.harftir. 0-1-2-3 diye sıralanır harfler.
for x in text: #burda text te yazılı metindeki harfleri tek tek x in içine çekiyoruz ve aşağıda da yazdırıyoruz.
    print(x)
print(len(text)) #length:uzunluk, len ise onun kısaltması,burda text'in uzunluğu ölçülüyor.
"""
"""
print("Lütfen,8 haneli bir şifrenizi girin.")
şifre=input()
gizli="55"
if şifre in gizli:
    print("Başarıyla girdiniz.")
if şifre not in gizli:
    print("Maalesef giremediniz.")
print(şifre not in gizli) # in ile not in arasındaki fark= in'de var mı? derken not in'de yok mu diyoruz. not in kullanırken o şey içeride varsa 'false' diye geçer yoksa 'true'diye geçer.
#----------
text= "Python is DOING well"
#print(text.upper()) #upper case,tüm harfleri büyük yazar.
#print(text.lower()) #lower case,tüm harfleri küçük yazar.
#print(text.strip()) #cümlenin başında ve sonunda boşluk varsa boşluğu kaldırır.
#print(text.replace("P","T")) #cümledeki P harfleri yerine T harfini koymaya yarar.
result=text.split(',') #split burda "," olan yerleri birbirinden ayırıyor.
print(result)
"""
"""
#-----------
#python kaçış karakterleri
print("python \n sava \n er") #burda ise her \n de bir alt satıra geçir yapar.
print("python \\ sava \\ er") #iki kere slash koyma sebebim birinci slash hata almadan yazılabilsin diye.
print("python\rsava\rer") #burda mantık \r den sonraki kelime önceki kelimenin üstüne yazılır.
print("python \t sava \t er") # \t bir tab boşluk bırakır.
print("python \b sava \b er") #backspace=silmek demek ve bir karakter sola kayar.
"""
"""
age=15
#text="Merhaba,Yaşım: "+str(age)
#print(text)
name="Hamza Uğuz"
text="My name is {1},I am {0}".format(name,age) #burda name format içinde 0.sırada ve age 1.sırada "{}" içine yazmam sayesinde hiç metin yazmadan sayı yoluyla içeri aktardık.
print(text)

age=15
name="Hamza Uğuz"
price= 19.54467457
text=f"My name is {name},I am {age} years old." #f-string(bu önerilir.)temel amacı int veri türündeki verileri str türüne yukardaki 2 ayrı yöntemle[1-str(age) 2-.format(name,age)]halletmek yerine daha basit şekilde halletmek.
print(text)
text2=f"The price is {price:.3f} turkish lira." #.3f virgülden sonraki ilk 3 ondalıklı sayıyı al anlamına gelir.
print(text2)
"""
"""
#string formatlama(basit kullanıcıdan sınav notlarını isteyip ortalamasını alıp ona geri sunma uygulaması:)
midterm_exam_score=input("Enter the midterm exam grade:")
final_exam_score=input("Enter the final exam grade:")
average_score=(float(midterm_exam_score)+float(final_exam_score))/2

result=f"your midtern exam score is {midterm_exam_score}\nyour final exam score is {final_exam_score}\nyour average score is {average_score}"
print(result)
"""
"""
#STRİNG METODLARI 1
#text="WELCOME TO my world.HOW İS İT going?"
#result=text.casefold() #bu lower ile aynı görevi görür yani harfleri küçültür ama bu daha fazla harfi küçültme yetkisine sahiptir.
text="hello F7f7f7 and py4th4on"
result=text.title() #burda title functionu her kelimeyi büyük harflere yazar.Sayılardan sonraki harfleride kelime sayarve büyük yazar.
print(result)
#https://www.doeda.com/hastanede-yatalak-kalan-oglu-gibi-oglani-iyilestirmek-isteyen-maturenin-cabalari
result=text.capitalize() #cümlenin ilk harfi büyük başlar.
result=text.swapcase() #cümledeki büyük harfleri küçük,küçük harfleri büyük yapar.
result=text.islower() #cümledeki tüm harfler küçükse true,bir harf bile büyükse false yapar.
if(result):
    print("Tüm harfleriniz küçük.")
else:
    print("Tüm harfleriniz küçük değil.")
result=text.isupper() #cümledeki tüm harfler büyükse true,bir harf bile küçükse false yapar.
if(result):
    print("Tüm harfleriniz büyük.")
else:
    print("Tüm harfleriniz büyük değil.")
result=text.center(47,"*") #center function ı,metinimizi ortalar ve sağa sola 1.parametrede kaç harflik metin varsa atıyorum 29 harf,ben 1.parametreye 47 yazarsam.47-29=18/2 sağdan ve soldan 9ar boşluk bırakır ve o boşluğa 2.parametrede yazılı olanı * koyar.eğer 2.parametre hiç yazmazsam boşluk koyardı.
print(result)
"""
###########ASCII tablosu 7bitten oluşur ve 127 karakter barındırır,günümüzde heryerde bu tablo kullanılır ve geçerlidir.#############
#1bayt=8bit 2bayt=16bit

#STRİNG METODLARI 2
"""
text= "Welcome to my world.My world is Python."
result=text.count("world",11,22) #Cümlenin 11.harfi ile 22.harfi arasında world kelimesini arıyor kaç tane varsa sayısal olarak kaç tane olduğunu result değişkenine yüklüyor.aşağıdaki print functionu ile de kullanıcının ekranına yansıtıyoruz.
print(result)
result=text.startswith("Welcome") #text cümlesi welcome ile başlıyorsa true başlamıyorsa false verir.
result=text.startswith("t",8,12) #Cümlede 8.harf ile 12.harf arası t harfi ile başlıyorsa true değeri verir,başlamıyorsa false.
result=text.endswith(".") #Cümle . ile bitiyorsa true,bitmiyorsa false değerini result değikenine atar.
text= "p\ty\tt"
print(text.expandtabs(3)) #expandtabs komutu text içindeki her bir harfin arasına ne kadar boşluk bırakabileceğimizi ayarlamak için kullanılır.
result=text.find("y",1,6) #find=bulmak,o harfini 1.-6. harf arasında arar.bulduğu yerin kaçıncı harf olduğunu da resulta kaydeder.
print(result)
result=text.isalnum() #alfanümerik  yani harf ve sayı dışında text içinde herhangi birşey bulunursa false verir.sadece harf,sayı varsa true değerini verir.BAK BOŞLUKTA OLMAYACAK.
print(result)
result=text.isalpha() #sadece harf olacak.boşluk,sayı işaret vs. olmaz.eğer olursa false verir.
result=text.isascii() #ascii karakterleri varya 127tane hepsi bir bite eşit.İşte onlar dışında ç,ö,ü vs. ingilizcede olmayan karakterler yazılırsa false verir.Onun dışında true verir.

print(text.isdecimal()) #isdecimal, sayı dışında herhangi birşey harf,işaret,boşluk olursa false verir.olmazsa true verir.
"""
#alttaki 6 satırı iyice incele format function:
"""
text="The price is only {price:.2f} turkish lira!"
text2="My name is {fname},I'm {age} years old.".format(fname="Fehmi",age=34)
text3="My name is {},I'm {} years old.".format("Fehmi",34)
text4="My name is {0},I'm {1} years old.".format("Fehmi",34)
print(text.format(price=69.99))
print(text2)
print(text3)
print(text4)
"""
#formatlama türleri(string=>string türleri=>format=>formatlama türleri(bu sıralamayı unutma he kanki.))
"""
text="we do not have {:<20} children." # {:<20} ifadesi bir aşağıdaki satırdaki format(7) ifadesindeki 7 yi koyar ve :<20 nin anlamı,7yi sola koy ve 7nin sağına 20birimlik boşluk koy demek. :>20 ise sağa 7yi koyar,sola da 20 birimlik boşluk koyar.
print(text.format(7))
text2="we do not have {:^10} children." #burda da 7 yi ortaya koyar sağa ve sola da 5birim-5birim şeklinde boşluk bırakır.
print(text2.format(7))
text3="The temperature is {:=10} degrees celsius" # {:=10} ifadesi bir aşağıdaki satırdaki -7 ifadesinin - ile 7 sini birbirinden ayırır ve araya 10 birim boşluk koyar, +7 ifadesinde de aynı mantık ama +7 deki + yı pozitif olduğu için göstermiyor.
print(text3.format(-7)) 
print(text3.format(+7))
text4="The temperature is between {:+} and {:+} degrees celsius." # {:+} ifadesi oraya gelecek sayının pozitif mi negatif mi olduğunu anlamak için kullanılır.
print(text4.format(-7,+7))
text5="The temperature is between {: } and {:} degrees celsius."
print(text5.format(-4,7))
text6="The universe is {:,} years old." # {:,} ifadesi 13,900,000 şeklinde ayırır sayıyı.
print(text6.format(13900000))
text7="The universe is {:_} years old." # her binlikten sonra _ ekler.
print(text7.format(13900000))
x=float('inf') #nan,inf,-inf ; nan=matematikteki tanımsız demek, inf=infinity sonsuz sayısına eşittir, -inf te - sonsuz anlamına gelir.
text8="The price is {0:F} turkish lira."
print(text8.format(x))
text9="Your number is {:.0%}"
print(text9.format(0.45))
text10="2132323"
result=text10.isdigit() #isdigit=cümlede sadece rakam olursa true farklı birşey olsa boşluk vs. false verir.
print(result)
a="FehmiUyar"
b="Fehmi Uyar"
c="Fehmi@Uyar"
d="FehmiUyar123"
print(a.isidentifier()) #isidentifier=Cümlede boşluk,@,-,.,,,:,; vs. olursa false verir. "_"olursa true verir bu istisna unutma.onun dışında sayı,harf olursa true verir.
print(b.isidentifier())
print(c.isidentifier())
print(d.isidentifier())
text11="2132323"
result1=text11.isnumeric() #sadece sayı olursa true başka birşey olursa false.negatif veya ondalıklı sayı olursa false verir.
text12="Hamza Uğuz 123 #?*>!"
result2=text12.isprintable() #isprintable= ekrana yazdırılabilirler olduğu sürece true, ekrana yazdırılamayan \n \r \b gibi {.2f} gibi komutlar olursa false verir.
text13="     "
result3=text13.isspace() #isspace=cümlenin içi tamamen boşsa true,eğer boşluk dışında başka birşey varsa false verir.
text14="Welcome To 7M8W World."
result4=text14.istitle() #title=her kelimeyi büyük harf yapar mesela 7W'de w harfini kelime olarak algılar ve w harfini büyük yazar. istitle= her kelimenin büyük harfle başladıysa TRUE başlamadıysa FALSE(yine her rakamdan sonraki harfi de kelime sayar.)
Names=("Fehmi","Murat","Ahmet","Mehmet","Cem","Hamza")
result5=",".join(Names) #join=katılmak demek, yani birden fazla değişkeni tek bir değişkende birleştirmeye yarar.Baştaki "," de birleştirirken araya , koy demek(yerine "/","-"vs. de koyabilirdim.)
print(result5)
myInfo={"Name":"Fehmi","Country":"Türkiye"}
Ayirac=","
result6=Ayirac.join(myInfo["Country"]) #myInfo içindeki Country=anahtar Türkiye=değer , key-value=anahtar-değer ikilisinde "Country":"Türkiye" olduğu için türkiyeyi join(myInfo["Country"]) diyerek çağırıyoruz ve Ayıraç sayesinde T,ü,r,k,i,y,e şeklinde ayırıyoruz.
print(result6)
"""
#string türleri devamı=
"""
text="strawberry"
result=text.ljust(19,"_") #ljust taki l harfi left=sol dan geliyor. text içindeki metni sola yatır ve 19 harf boşluk bırak demek.strawberry 10 harf, 19-10=9 harf boşluk bırakır."_" koyarak boşluğa _ koydururum.
print(result,"is my favorite fruit")
text2="strawberry"
result2=text2.rjust(19,"_") #ljustun, rjust olmuş hali.left yerine right oldu.kelime sağa yattı soluna "_" kondu 9 tane.
print(result2,"is my faourite fruit")
text3="...BMW..."
result3=text3.strip(".") #strip'in olayını önceki satırlarda anlatmıştım.Şimdi rstrip ve lstrip konusuna geldim.lstrip solu , rstrip sağı siler.ne sileceğine de (".") diyerek . ları silceğine karar verdim.hiç birşey yazmasaydım boşlukları kaldırıcaktı.
print(result3)
text4="...BMW..."
result4=text4.rstrip(".")
print(result4)
text5="...BMW..."
result5=text5.lstrip(".")
print(result5)
text6="Hello,Python"
result6=str.maketrans("P","T") #maketrans= çevir-yap, "P" harfi, "T" harfine dönüşür ve bu işlem result6 değişkenine kaydedilir
print(text6.translate(result6)) #text6 değişkenine translate=çevirmek function'ı ile result6 değişkeni içindeki komut uygulanır.
text7="I could eat strawberry all day"
result7=text7.partition("strawberry") #partition=cümleyi 3'e ayırır. 2.ayırdığı yeri "strawberry" olarak ayarladım.
print(result7)
text8="I could eat strawberry all day"
result8=text8.replace("strawberry","pineapple") #strawberry yerine pineapple koymaya yarar replace.
print(result8)
text9="I could eat strawberry all strawberry strawberry day strawberry"
result9=text9.replace("strawberry","pineapple",3) #strawberry olan 3 tane yeri pineapple ile değiştirir.
print(result9)
"""
#####Aritmetik ve Atama op. ara konu telden işlendi#####
#Bitsel Düzeyde atama operatörleri
#and
x=5
x &=3 #burda or ve and olmak üzere 2 operatörü işliyoruz, bu klasik 9.sınıf matematik mantık konusuyla aynı or da 01=1 10=1 11=1 00=0,and de ise 01=0 10=0 00=0 11=1 di. and yukardaki ifadeyle gösterilir ve bitsel düzeyde x=5 değişkeniyle 3 ün bitsel karşılıklarını yazar.altlı üstlü yazdıktan sonra çıkan sonuç 4 bit düzeyinde 0001 olur ve 2^0=1 olduğu için cevap aşağıdaki printte 1 olur.
print(x)
#or
y=7
y |=12 #or ise böyle gösterilir.
print(y)
#xor
z=7
z ^=12 #xor operatörü "ya da" anlamı katar. 01=1 10=1 00=0 11=0 dı.
print(z)
#