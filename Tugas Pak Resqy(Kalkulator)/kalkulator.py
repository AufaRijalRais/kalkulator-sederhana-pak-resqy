def kalkulator():
    print("=== KALKULATOR SEDERHANA ===")
    print("Pilih operasi:")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Modulus (%)")
    
    while True:
        try:
            # Input pilihan operasi
            pilihan = input("\nMasukkan pilihan (1/2/3/4/5): ")
            
            if pilihan not in ['1', '2', '3', '4', '5']:
                print("Pilihan tidak valid! Silakan pilih 1-5")
                continue
            
            # Input angka
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            
            # Operasi kalkulasi
            if pilihan == '1':
                hasil = angka1 + angka2
                print(f"\nHasil: {angka1} + {angka2} = {hasil}")
                
            elif pilihan == '2':
                hasil = angka1 - angka2
                print(f"\nHasil: {angka1} - {angka2} = {hasil}")
                
            elif pilihan == '3':
                hasil = angka1 * angka2
                print(f"\nHasil: {angka1} × {angka2} = {hasil}")
                
            elif pilihan == '4':
                if angka2 == 0:
                    print("Error: Tidak bisa membagi dengan nol!")
                else:
                    hasil = angka1 / angka2
                    print(f"\nHasil: {angka1} ÷ {angka2} = {hasil}")
                    
            elif pilihan == '5':
                if angka2 == 0:
                    print("Error: Tidak bisa modulus dengan nol!")
                else:
                    hasil = angka1 % angka2
                    print(f"\nHasil: {angka1} % {angka2} = {hasil}")
            
            # Tanya apakah ingin lanjut
            lanjut = input("\nApakah ingin menghitung lagi? (y/n): ").lower()
            if lanjut != 'y':
                print("Terima kasih telah menggunakan kalkulator!")
                break
                
        except ValueError:
            print("Error: Masukkan angka yang valid!")
        except Exception as e:
            print(f"Terjadi error: {e}")

# Jalankan kalkulator
kalkulator()