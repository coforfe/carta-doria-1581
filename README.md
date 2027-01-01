# Juan Andrea Doria to Philip II, 6 October 1581: "20 thousand ducats a month"

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher](https://github.com/coforfe/cartas-cifradas).**

> **Status:**
> - **It was already deciphered in its own time.** The "Descifrada" is in the same bundle, number 75. This page is not a first reading.
> - **What it adds:** we read the cipher duplicate without knowing of that copy, closed the reading, and compared them afterwards. **96.0 % of the words and 99.2 % of the letters agree.** It is a check of the key on 70 lines that were not used to build it.
> - **The key is not ours:** it is the table of the Genoa embassy of 1577, rebuilt by **Brice Dudout** in Cyphersolver. We add three words and two rules of writing.
> - Cyphersolver issue: [5936](https://github.com/dbourdeau/cyphersolver/issues/5936).

**Go to:** [What it says](#what-it-says-in-english-and-spanish) · [Context and people](#historical-context-and-people) · [The key and the system](#the-key-and-the-cipher-system) · [The comparison](#the-comparison-with-the-decipherment) · [Limits](#limits) · [Reproduce it](#how-to-reproduce-it)

## Summary

*1 January 2027.*

The Huguenots, the French Protestants, offer the Catholic King to make war on the King of France. **Juan Andrea Doria**, who commands galleys in the pay of Philip II, reports it:

- **The offer.** The lord of Zuccarello brings him a Frenchman. If the King pays **20 thousand ducats a month for three years**, the Prince of Condé and the Prince of Navarre, the future Henry IV, will rise throughout the kingdom.
- **The conditions.** They ask for the release of two leaders held in Flanders, Turenne and La Noue. They offer sureties in Strasbourg, Wittenberg and Frankfurt, and six hostages.
- **Doria's answer.** He says he does not think the King will want to enter into this, but he does not close the door. He gives the man a cipher to write with, and warns: no money "to such men" before seeing deeds.
- **News from Marseille,** where a man of his has spoken with a confidant of the governor of Provence.

The letter is in the Archivo General de Simancas and can be seen in PARES: the [decipherment](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3644391) is EST,LEG,1415,75; the cipher original, number 76, is in the same record; and the [cipher duplicate](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3644398), the one we read, is number 77.

"Cipher", "key" and "decipher" refer here only to this sixteenth-century text.

## What it says, in English and Spanish

Everything is in cipher except the greeting, the farewell and the signature. Spelling and punctuation of the Spanish are modernised; in brackets, what was corrected with the decipherment. The text as it comes out of the table is in [`resultados/renglones.txt`](resultados/renglones.txt).

| English | Spanish |
|:---|:---|
| The man I sent to Marseille has come back. He spoke with Antonio Maria Spinola, who now professes to be very close to the Grand Prior of France, and who denied having dealt with Don Juan de Idiáquez about that business of Monsieur de Cars, but in such a way that my man saw he did so because he did not trust him. So he was very guarded throughout, and yet he told him that, when I pass by Marseille with Her Majesty the Empress, he would come out to speak with me, though he did not know how he could do it alone. | El hombre que envié a Marsella volvió; y habiendo hablado a Antonio María Espinola, el cual profesa ahora de ser muy privado del Gran Prior de Francia, le negó de haber tratado con don Juan de Idiáquez de aquella plática de Mos de Cars, pero de manera que conoció que lo hacía porque no se fiaba de él; y así anduvo siempre muy cerrado, y todavía le dijo que, en pasando yo por Marsella con la Majestad de la Emperatriz, saldría a hablarme, aunque no sabía cómo lo podría hacer a solas. |
| He added that there they took war with Your Majesty as begun, because of the Duke of Alençon's successes in Flanders; that the Duke of Mayenne was lingering in the Dauphiné with the army, because they fear that Your Majesty's galleys may do some harm in Provence; and that the King of France had ordered the Grand Prior to have Toulon fortified, but he did not know what could be done, since they had not a penny. | Añadió que allí se tenía por rota la guerra con V. Majestad por los prósperos sucesos del duque de Alençon en Flandes, y que el de Umena se iba entreteniendo en el Delfinado con el ejército porque tienen miedo que las galeras de V. Majestad no hagan algún daño en la Provenza; y que el Rey de Francia había ordenado al Gran Prior que hiciese fortificar a Tolón, pero que no sabía lo que se podría hacer, pues no tenían un real. |
| The same man also tells me that, while he was in Marseille, there was a great brawl between some Carcistes and the people of the place, in which one Carciste died, 8 were wounded and 2 arrested; and that they came close to killing Monsieur de la Mota, saying that he was one of the heads of those Carcistes. In short he says that, from what he has understood and seen, although all seem to be united and the Grand Prior shows great friendship to Monsieur de Cars, he still thinks that Cars would very easily rise if he had some help in money, since he cannot be sure of the will of his enemies, who are many. | También me refiere el dicho hombre que, mientras estuvo en Marsella, hubo una gran pendencia entre algunos carsistas y los del lugar, en la cual murió un carsista y quedaron heridos 8 y 2 presos; y que poco faltó que no matasen a Mos de la Mota, diciendo que era una de las cabezas de los dichos carsistas. Y en suma dice que, por lo que ha entendido y visto, aunque en apariencia parece que todos están unidos y que el Gran Prior hace muy grande amistad a Mos de Cars, todavía cree que el dicho Mos de Cars revolvería muy fácilmente si tuviese algún socorro de dinero, pues no se puede asegurar de la voluntad de sus enemigos, que son muchos. |
| And this is the little that the man has been able to find out. When I pass by Marseille, if the weather allows, I will try to speak to Antonio Maria myself, and see and learn what he says; and I will report to Your Majesty what happens. | Y esto es lo poco que ha podido sacar el dicho hombre. En [pasando] por Marsella, si el tiempo diere lugar, procuraré de hablar [yo] mismo [al] dicho Antonio María, y ver y saber lo que dice; y de lo que sucediere daré cuenta a V. Majestad. |
| Scipione del Carretto, lord of Zuccarello, also came, and with him Monsieur de Baudijer, who plainly has served Bellegarde and has been a comrade of Monsieur de Anselme, and for whom this is not the first time in dealings of this kind. He began to talk to me and to ask me for many things, but in the end it came down to this: if Your Majesty ordered 20 thousand ducats a month to be paid, 4 months at a time and in advance, the Prince of Condé and the Prince of Navarre, with the party and following of the Huguenots, would make war on the King of France in every part of his kingdom; but they would want to be sure that this help would not fail them for 3 years. | También vino Scipión del Carreto, señor de Zucarelo, y con él Mos de Baudijer, el cual bien se conoce que ha servido a Bellagarda y ha sido camarada de Mos de Anselmo, y que esta no es la primera vez que ha tratado semejantes pláticas. Entró a hablarme y a pedirme muchas cosas, pero en fin vino a resumirse en que, mandando V. Majestad pagar 20 mil ducados al mes, y de 4 en 4 meses adelantados, el príncipe de Condé y el de Navarra, con bando y séquito de los hugonotes, moverían guerra al Rey de Francia en todas las partes de su reino; pero querrían ser seguros de que no les ha de faltar este socorro por 3 años. |
| And they ask for the release of the Viscount of Turenne and of La Noue, who are prisoners in Flanders. They would give as surety two merchants in Strasbourg, 2 in Wittenberg and two in Frankfurt, both for the money paid to them and for the fulfilment of what they promised. He also says that they would give 6 leading hostages: 2 from the Dauphiné, 2 from Languedoc and 2 from Guyenne, who could be seized in Milan under colour of being suspected. | Y piden que se libre al vizconde de Turena y al de la Nua, que están presos en [Flandes]; y ellos darían fianza de dos mercaderes en [Strasburg], 2 en Vitemberg y dos en Francfort, así por el dinero que se les fuese pagando como por el cumplimiento de lo que prometiesen. También dice que darían 6 ostajes principales: 2 del Delfinado, 2 de Lenguadoque y 2 de Guiena, los cuales se podrían mandar tomar en Milán, so color que se tiene sospecha de ellos. |
| When I asked him how he knew all this, he told me that Monsieur de Caliñam, a person of great credit among them, had discussed it with him. I answered that I did not think that Your Majesty, who has so far kept such good peace with the King of France, would decide to enter into this; and that, even if war broke out between them, neither would you decide to help and ally yourself with those of the new religion; for it seemed to me that neither this man nor others should be able to presume that I had listened to such talk by order, or with the knowledge, of Your Majesty. | Y preguntándole yo cómo sabía todo esto, díjome que Mos de [Caliñam], que es [persona] de mucho crédito entre ellos, lo había tratado con él. Respondile que no creía que V. Majestad, continuando hasta ahora tan buena paz con el Rey de Francia, se resolvería de meterse en esto; y que, aunque se rompiese la guerra entre ellos, no se resolvería tampoco de ayudar y de coligarse con [los] de la nueva religión, pareciéndome que no convenía que este hombre ni otros pudiesen presumir que había dado oído a semejantes pláticas con orden o sabiduría de V. Majestad. |
| And so as not to let the matter drop, I sent him off saying that I would inform Your Majesty of the good will with which he sought occasions to be of use in your royal service, and that he should not leave his house until I write to him. He asked me for a cipher; I gave it to him. I think he would rather have had money. I did not think fit to give him any, for I do not believe it right to give such men anything before seeing deeds; and if Your Majesty should want these pursued, there should be no lack of a way to do it with the secrecy that such a matter requires. | Y por no desasir la plática, despedile con decir que avisaría a V. Majestad de la voluntad con que él buscaba ocasiones para emplearse en su real servicio, y que no se parta de su casa hasta que yo le escriba. Pidiome una cifra; dísela. Creo tomara de mejor gana dineros. No me pareció dárselos, porque no creo que conviene dar a hombres tales nada antes de ver obras; las cuales, si V. Majestad querrá que se procuren, no deberá de faltar forma para hacerlo con el secreto que tal plática requiere. |
| May Our Lord keep the Sacred, Catholic, Royal person of Your Majesty, as we your servants and vassals desire. From Genoa, 6 October 1581. Your very humble and very obliged servant and vassal, who kisses your hands, Juan Andrea Doria. | Guarde Nuestro Señor la S. C. R. persona de V. Majestad como sus criados y vasallos deseamos. De Génova, a 6 de octubre 1581. Muy humilde y muy obligado servidor y vasallo que sus manos besa, Juan Andrea Doria. |

## Historical context and people

**October 1581.** Doria is about to carry in his galleys the Empress Maria, the King's sister, who is returning to Spain. France and Spain are at peace, but the Duke of Alençon, brother of the King of France, is fighting Philip II in Flanders.

**The offer fits what is known:**

- The Viscount of **Turenne** was captured near Cambrai in 1581 and [was not free until 1584](https://en.wikipedia.org/wiki/Henri_de_La_Tour_d'Auvergne,_Duke_of_Bouillon). "El de la Nua" is **François de La Noue**, [a prisoner since May 1580](https://en.wikipedia.org/wiki/Ingelmunster) (our identification).
- Two months earlier another agent of the King proposed paying 60,000 escudos to the Huguenot leader of the Dauphiné. It is in our [Sfondrato letter of August 1581](https://github.com/coforfe/carta-sfondrato-1581).
- **"Mos de Caliñam"** is probably Soffrey de Calignon, who negotiated on behalf of that leader, Lesdiguières: there are [instructions for him of 26 July 1581](https://archives.bge-geneve.ch/ark:/17786/vtac462baee21b2c70c) (inferred).

**The "carsistas"** are the [Carcistes](https://fr.wikipedia.org/wiki/Carcistes), the Catholic party of the Count of Carcès, here "Mos de Cars". The **Grand Prior** is [Henri d'Angoulême](https://en.wikipedia.org/wiki/Henri_d'Angoul%C3%AAme), governor of Provence.

**Other names:** *el de Umena*, the Duke of Mayenne; *Scipión del Carreto*, marquis of [Zuccarello](https://it.wikipedia.org/wiki/Marchesato_di_Zuccarello); *Bellagarda*, Marshal Bellegarde (inferred). Of *Baudijer* and *Mos de la Mota* we know no more: **NOT VERIFIED**.

**We do not know what the King answered.** We have not looked for it.

## The key and the cipher system

Each sign is a syllable. The **number** gives the consonant; the **mark** behind it, the vowel; and the **stroke** above, the consonant that closes the syllable. Example: `7o^` `24i` `nu` `10^` `6o` = *con-ti-nu-an-do*.

| Number | 2 | 6 | 7 | .7 | 8 | 11 | 12 | 13, 14 | 15 | 16 | 17 | 20 | 21 | 22 | 23 | 24 | 25 | 28 | 29 |
|:---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Value | f | d | c | ch | b | g | h | i, j | l | m | n | p | qu | r | s | t | v | y | z |

| Number | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 9, 10 | 3, 4 | 18, 19 |
|:---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Value | br | cr | dr | fr | gr | pr | tr | vr | a | e | o |

| Behind | cross `+` | dot `.` | loop `i` | hook `o` | short stroke `u` |
|:---|:-:|:-:|:-:|:-:|:-:|
| Value | a | e | i | o | u |

| Above or below | `^` | bar `_` | tilde `v` | ´ `'` | ` `` ` `` ` | two dots `:` | bar below `=` |
|:---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Value | n | s | r | l | m | double letter; with n, ñ | r becomes l |

- **Single letters** stand for themselves, with the same marks.
- **Words in code** (`x` = a cross above): `46` allí, `62` así, `65+` avisa, `67` aunque, `79+` buena, `6x` pero, `21x` porque, `87x` señor, `89x` servicio, `92x` siempre, `113x` también, `145x` V. Majestad, `Lo` cosa, `Zom` para, `qua` dicho, `quol` galera, `pel` Francia, `til` guerra, `fum` lugar, `pam` mucho, `yum` otro.
- **New here, confirmed by the decipherment:**
  - one word: `51` **año** (year). Two others that we gave as new had already been published (corrected on 1 January 2027): `xul` **hombre** (man), by Andrew Aymeloglu and Brice Dudout; `41x` **cual** (which), by Brice Dudout and in the folder `farnese1580`;
  - **a loop ∞ above** says that the number is a real number: 20 thousand ducats, 6 hostages;
  - **a small 3 or 4 above cancels the sign**, like the 2 we had seen in the [letter of 1578](https://github.com/coforfe/carta-doria-1578). There are four cases, and they are in the original too.
- **Where the rest comes from:** the folders [`idiaquez1577`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/genova1580/idiaquez1577), `doria1577` and `doria1581` by Brice Dudout and [`genova1580`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/genova1580) by Andrew Aymeloglu, with values by WAINUT and coforfe. The system is the one Devos and Tomokiyo call Cp.30.

The table the program uses is in [`analisis/tabla_genova_1577.py`](analisis/tabla_genova_1577.py).

## The comparison with the decipherment

The reading was closed in the [first commit](https://github.com/coforfe/carta-doria-1581/commits/main) before number 75 was opened.

| | Number |
|:---|:---:|
| Lines in cipher | 70 |
| Signs | 1,360 |
| Words in cipher | 722 |
| Marked as sure before comparing | 714 (98.9 %) |
| Sure in Cyphersolver's stricter count | 712 (98.6 %) |
| Same as the decipherment, spelling aside | 693 (96.0 %) |
| Same letters | 99.2 % |

There are 29 differences, all in [`resultados/comparacion.json`](resultados/comparacion.json):

- **Six are slips in the cipher**, which we had already marked: *possando*, *y mismo*, *Flande*, *Straburg*, *lol*, and "pero" where the decipherment has "persona". In the original we have seen the same *possando*, *y mismo*, *lol* and "pero".
- **One is ours:** we missed the two dots of the *ñ* in *Caliñam*.
- **One belongs to the duplicate:** it writes "a dicho"; the original, "al dicho".
- **The rest are spellings or retouches by the person who deciphered it:** *Belagarda*, *Bitemberg*, *Lenguadoc*, *haura tratado*, *oydos*, or a "con" that was skipped.

**Control.** The table scores −2.09 with the four-letter sequences of the *Quijote*. The best of 1,000 shuffled tables scores −3.46 (seed 20280102).

## Limits

- **The reading was not blind to the table:** whoever copied the signs knew it. It was blind to the decipherment.
- **A single copy of the signs,** made by an AI model (Claude). Of the original, number 76, we have only looked at some passages.
- **It may already be in print** in Vargas-Hidalgo, [*Guerra y diplomacia en el Mediterráneo*](https://catalog.princeton.edu/catalog/9941137233506421) (2002). We have not consulted it: **NOT VERIFIED**.
- **No expert** has reviewed this page.

## How to reproduce it

1. How the signs are copied: [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md). The copies: [`transcripcion/`](transcripcion/).
2. Reading: `python3 -I analisis/leer_carta.py .`
3. Comparison: `python3 -I analisis/comparar.py .`
4. Control: `python3 -I analisis/control_barajado.py . PATH_QUIJOTE.txt`, with [Project Gutenberg number 2000](https://www.gutenberg.org/ebooks/2000).

## Credits

- Document: España. Ministerio de Cultura. Archivo General de Simancas, EST,LEG,1415,75-77. No image is reproduced here.
- Key: Brice Dudout, Andrew Aymeloglu and WAINUT, in [Cyphersolver](https://github.com/dbourdeau/cyphersolver); entry [745](https://cyphersolver.com/solve/745.html).
- Text, CC BY 4.0; programs, MIT.
