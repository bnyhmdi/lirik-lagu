import sys
import time

def jalanin_lirik():
    lirik = [
        ("Lilakno lungaku", 0.17),
        ("Lurusno dalan mlakumuu", 0.14),
        ("Rabakal tak ganggu urusanmuuuuu", 0.15),
        ("Mlaku dewe-dewe", 0.13),
        ("Kowe wes karo liyane", 0.16),
        ("Mugo gusti", 0.12),
        ("Maringi restune", 0.12),

    ]
    
    delay = [0.3, 1.9, 3.1, 0.9, 2.0, 1.0, 1.0]
    print("\n>lilakno<")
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