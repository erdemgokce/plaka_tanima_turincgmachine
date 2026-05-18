class PlakaTuringMakinesi:
    def __init__(self, plaka):
        self.bant = list(plaka) + ['_']
        self.kafa = 0
        self.durum = 'q0'
        self.gecis_tablosu = self._tablo_olustur()

    def _tablo_olustur(self):
        tablo = {}
        rakamlar = "0123456789"
        harfler = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        for r in rakamlar: tablo[('q0', r)] = ('q1', '->')
        for r in rakamlar: tablo[('q1', r)] = ('q2', '->')
        for h in harfler: tablo[('q2', h)] = ('q3', '->')
        for h in harfler: tablo[('q3', h)] = ('q4', '->')
        for r in rakamlar: tablo[('q4', r)] = ('q5', '->')
        for r in rakamlar: tablo[('q5', r)] = ('q6', '->')
        for r in rakamlar: tablo[('q6', r)] = ('q7', '->')
        tablo[('q7', '_')] = ('KABUL', 'N')

        return tablo

    def yazdir(self, okunan, hareket):
        bant_gorunumu = "".join(self.bant)
        kafa_isareti = " " * self.kafa + "^"
        print(f"Mevcut Durum: {self.durum:<10} | Okunan: {okunan:<8} | Hareket: {hareket:<2} | Bant: {bant_gorunumu}")
        print(" " * 66 + kafa_isareti)


    def calistir(self):
        print(f"\n--- Simülasyon Başlıyor ---")
        
        while self.durum not in ['KABUL', 'RED']:
            if self.kafa >= len(self.bant):
                self.durum = 'RED'
                break
                
            okunan = self.bant[self.kafa]
            yeni_durum, yon = self.gecis_tablosu.get((self.durum, okunan), ('RED', 'N'))
            
            self.yazdir('boşluk' if okunan == '_' else okunan, yon)
            
            self.durum = yeni_durum
            if yon in ['R', '->']:
                self.kafa += 1

        print(f"\nSONUÇ: {self.durum}")
        print("---------------------------\n")

def main():
    print("=== Turing Makinesi Araç Plaka Tanıyıcı ===")
    print("Format: (Örn: 55AB123)")
    
    kullanici_plakası = input("Lütfen kontrol edilecek plakayı giriniz: ").strip()
    
    if not kullanici_plakası:
        print("Geçersiz giriş yaptınız.")
        return

    makine = PlakaTuringMakinesi(kullanici_plakası)
    makine.calistir()

if __name__ == "__main__":
    main()
