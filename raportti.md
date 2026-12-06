Breakout – Tiilien rikkomispeli

1. Työn tavoitteet

Harjoitustyön tavoitteena oli suunnitella ja toteuttaa Python-ohjelmointikielellä toimiva Breakout-peli. Työn tarkoituksena oli harjoitella ohjelmistokehityksen perusteita, tutustua Pygame-kirjaston käyttöön sekä oppia rakentamaan toimiva peli ohjelmakoodin avulla.

Tavoitteena oli toteuttaa peli, jossa pelaaja ohjaa mailaa ja yrittää pallon avulla rikkoa ruudun yläosassa olevat tiilet. Pelissä on tarkoitus kerätä mahdollisimman paljon pisteitä menettämättä kaikkia elämiä.

2. Käytetyt teknologiat

Työssä käytettiin seuraavia teknologioita ja työkaluja:

Python 3.11: Pelin ohjelmointikieli.

Pygame 2.6.1: Python-kirjasto, jonka avulla toteutettiin pelin grafiikka, tapahtumien käsittely ja pelin toiminnallisuus.

Visual Studio Code: Ohjelmointiympäristö, jossa koodi kirjoitettiin ja testattiin.

Git ja GitHub: Versionhallintaan ja projektin tallentamiseen sekä jakamiseen tarkoitettuja työkaluja.

3. Toteutus

Peli toteutettiin Pythonilla Pygame-kirjastoa hyödyntäen. Pelin ikkunan koko on 800 × 600 pikseliä. Pelaaja ohjaa mailaa näppäimistön vasemmalla ja oikealla nuolinäppäimellä.

Pelin pallon liike toteutettiin muuttamalla sen x- ja y-koordinaatteja jokaisella pelikierroksella. Pallo kimpoaa pelialueen seinistä ja pelaajan mailasta. Jos pallo putoaa pelialueen alareunan yli, pelaaja menettää elämän.

Pelissä on viisi riviä tiiliä, ja tiilet on jaettu kolmeen eri tyyppiin:

Tavalliset tiilet antavat 10 pistettä.

Kultaiset tiilet antavat 50 pistettä.

Vahvat tiilet vaativat kaksi osumaa ja antavat 20 pistettä.

Pelaajan pisteet ja jäljellä olevat elämät näytetään pelin aikana. Pallon nopeus kasvaa aina, kun pelaaja saavuttaa seuraavan 100 pisteen rajan. Pelissä on kolme elämää. Kun kaikki tiilet on rikottu, pelaaja voittaa. Jos kaikki elämät menetetään, peli päättyy häviöön.

Peli voidaan aloittaa uudelleen painamalla ENTER-näppäintä pelin päätyttyä.

Ohjelman rakenne

Ohjelma jaettiin kolmeen Python-tiedostoon, jotta koodi olisi selkeämpää ja helpommin ylläpidettävää:

main.py: Sisältää pelin päätoiminnallisuuden, tapahtumien käsittelyn, pelisilmukan ja piirtämisen.

settings.py: Sisältää pelin asetukset, kuten ikkunan koon, värit, nopeudet ja tiilien mitat.

bricks.py: Sisältää tiilien luomiseen liittyvän toiminnallisuuden.

Tiedostojen jakaminen omiin tehtäviinsä helpottaa ohjelman jatkokehitystä ja tekee koodista selkeämpää.

4. Oppimani asiat

Työn aikana opin käyttämään Pygame-kirjastoa yksinkertaisen pelin toteuttamiseen. Opin muun muassa käsittelemään näppäimistön tapahtumia, piirtämään pelielementtejä ruudulle sekä toteuttamaan objektien liikettä ja törmäysten tunnistamista.

Opin myös käyttämään muuttujia ja ehtolauseita pelin toiminnan ohjaamiseen. Pisteiden, elämien ja pelin eri tilojen hallinta auttoi ymmärtämään, miten useat ohjelman osat toimivat yhdessä.

Yksi tärkeä oppimiskokemus oli ohjelmakoodin jakaminen useampaan tiedostoon. Asetusten ja tiilien luomisen erottaminen omiin tiedostoihinsa selkeytti ohjelman rakennetta.

Lisäksi opin käyttämään Visual Studio Coden Python-tulkinta-asetuksia sekä Git-versionhallinnan ja GitHubin perusteita.

Työn haastavimmaksi osuudeksi osoittautui tapahtumien käsittelyn toteuttaminen. Aluksi oli vaikeaa saada pelin näppäimistöohjaus ja muut tapahtumat toimimaan halutulla tavalla. Työskentelyn edetessä ymmärsin kuitenkin paremmin, miten Pygamen tapahtumasilmukka toimii ja miten tapahtumia käsitellään ohjelmassa. Lopulta tapahtumien käsittely onnistui jopa odotettua paremmin, mikä oli yksi työn onnistuneimmista asioista.

5. Jatkokehitysideat

Peliä voisi kehittää edelleen lisäämällä siihen uusia ominaisuuksia. Mahdollisia jatkokehitysideoita ovat esimerkiksi:

Erilaiset tasot, joissa tiilien määrä ja vaikeustaso kasvavat.

Erikoisesineet, joista pelaaja voisi saada esimerkiksi suuremman mailan tai hitaamman pallon.

Äänitehosteet pallon osuessa mailaan tai tiileen.

Aloitusvalikko ja pelin tauotustoiminto.

Parhaiden pisteiden tallentaminen tiedostoon.

Pelin ulkoasun ja animaatioiden kehittäminen.

6. Yhteenveto

Harjoitustyön tuloksena syntyi toimiva Breakout-peli, jossa on pallon ja mailan liike, tiilien rikkominen, pisteytys, elämät sekä voitto- ja häviötilanteet.

Työ opetti käytännössä Python-ohjelmointia, Pygame-kirjaston käyttöä ja ohjelman rakenteen suunnittelua. Erityisesti opin, miten pelin eri toiminnallisuudet voidaan jakaa selkeisiin kokonaisuuksiin.

Harjoitustyö oli hyvä tapa soveltaa ohjelmoinnin perusteita käytännön projektiin ja kehittää omaa ongelmanratkaisukykyäni.
