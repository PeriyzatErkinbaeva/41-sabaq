#-------------------------------------------Random metodi (Tolilq)-----------------------------------------
import random
#random.random() ---------------------------------------------------------------------Random.random funkcyasi
# san = random.random()
# print(san)
# san = random.randint(1, 11) 
# miyweler = ['alma', 'shabdal', 'almurt', 'Juzim', 'shabdal', 'banan']
# random_miyweler = random.choice(miyweler) 
# print(random_miyweler)
# sanlar = [1,2,3,4,5,6,7,8,9,]
# random.shuffle(sanlar)
# print(sanlar)
# san = random.uniform(1.5, 10.6)
# print(san)
# atlar = ['Periyzat', 'Ramyza', 'Tumaris', 'Dinara', 'Durdana', 'Sardar']
# b = random.sample(atlar, 2)
# print(b)
#----------------------------------------------Misallar-----------------------------------------------------
# a = int(input('Randomnin baslaniw bolimin jazin: '))
# b = int(input('Randomnin Tamamlaniw bolimin jazin: '))
# c = random.randint(a, b)
# print(c)
#---------------------------------------------------oyin--------------------------------------------------
# a = int(input('1,10 ga shekemgi randomn san jazin:'))
# oylagan_san = random.randint(1, 11)
# if a == oylagan_san:
#     print('Taptiniz')
# else:
#     print(f'Siz utildiniz {oylagan_san} san oylangan edi!')
# -----------------------------------------------------quramali oyin-------------------------------------
# a = random.randint(1, 10)
# print('Men 1-10 ga shekemgi 1 san oyladim soni siz tawin')
# while True:
#     b = int(input('oylagan sandi jazin: '))
#     if b < a:
#         print('Ukenlew san jazin')
#     elif b > a:
#         print('Kishilew san jazin')
#     else:
#         print('Taptiniz')
#         break

#-----------------------------------------------Quramali oyin----------------------------------------------------
# a = random.randint(1, 10)
# print('men 1-10 ga shekemgi 1 san oyladim siz soni tabiwiniz ushun 3 imkanyatiniz bar')
# imkanyat = 3
# while imkanyat > 0:
#     b = int(input(f'Sandi jazin sizdin hazirgi imkanyatiniz {imkanyat}:'))
#     if b < a:
#         print('ulkenlew san jazin')
#     elif b > a:
#         print('kishilew san jazin')
#     else:
#         print('Siz taptiniz!')
#         break
#     imkanyat-=1
# if imkanyat == 0:
#     print(f'imkanyatiniz qalmadi men oylagan san:{a}')