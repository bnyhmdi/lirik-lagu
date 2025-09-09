import sys
import time

def jalanin_lirik():
    lirik = [
        ("Duh sayang ngapuntene saestu", 0.1),
        ("yen dereng saget nuruti opo karepmu", 0.1),
        ("tapi ojo sumelang ono dino liyane", 0.1),
        ("bakal tak upayake mbuh kepie corone", 0.1),
        ("Tresnokuuu", 0.1),
        ("ora bakal luntur sayangku", 0.1),
        ("rabakal goyah senajan kahanane bubrah", 0.1),
        ("aku bakal setia ora mungkin mendua", 0.1),
        ("matursuwun sampun ono ngancani neng sabendino", 0.1),
    ]
    
    delay = [0.35, 0.4, 0.4, 0.4, 0.1, 0.3, 0.3, 0.3, 0.4]
    print("\nSabar - Sadewok")
    time.sleep(2)
    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay[i])
        print('')
    print("code by bnyhamdi")

jalanin_lirik()