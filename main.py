while True:
    print('Das ist das Nerd Quiz, willst du teilnehmen?')

    teilnehmen = input('Willst du teilnehmen? ja/nein?\n')

    if teilnehmen == 'nein':
        break

    ja_count = 0

    print('Ok, die Regeln sind folgende:')
    print('1. Du darfst nur mit ja und nein antworten.')
    print('2. Du musst das Ergebnis akzeptieren.')

    bereit = input('Also, bist du bereit? ja/nein?\n')

    if bereit == 'nein':
        break

  #1.Frage
    print('1.Kannst du den Zauberwürfel lösen?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
#2.Frage
    print('2.Kannst du programmieren?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
#3.Frage
    print('3.Kannst du Schach spielen?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
#4.Frage
    print ('4.Hattest du schonmal eine 1 in Informatik?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
 #5.Frage     
    print ('5.Bist du ein Anime Fan?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
 #6.Frage    
    print ('6.Hast du mindestens 3.Apps auf deinem Handy die du schonmal für IT Projekte genutzt hast?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1

#7.Frage
    print ('7.Hast du schonmal Stundenlang im Netz nach einer Lösung für irgendetwas gesucht?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
#8.Frage
    print ('8.Hast du schonmal ein elektronisches Gerät auseinander gebaut nur um dir die Hardware anzusehen?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
#9.Frage
    print ('9.Hast du schonmal jemanden versucht etwas für dich ganz logisch klingendes zu erklären, und die Person hat es einfach nicht verstanden?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
#10.Frage
    print ('10.Bist du gut in Mathe?')
    if input('ja/nein\n') == 'ja':
        ja_count += 1
      

    # Zusätzliche 7 Fragen
  #  for i in range(7):
     #   print('Text')
#        if input('ja/nein\n') == 'ja':
  #          ja_count += 1

    print('Und die Auswertung ist:')

    if ja_count == 10:
        print('Berühre mal Gras, du kranker Nerd!\n')
    elif ja_count == 5:
        print('Du bist ganz ok. Lern aber trotzdem mal mehr.\n')
    elif ja_count == 0:
        print('Du hast ja gar nichts im Kopf. Du Dummkopf!\n')
    elif ja_count < 5:
        print('Du musst mehr lernen, Dummkopf!\n')
    elif ja_count > 5:
        print('Du bist immer noch dumm!\n')

  
    nochmal = input('Willst du nochmal?\nja/nein\n')

    if nochmal != 'ja':
        break  
    
print("Programm beendet.")















