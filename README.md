 Python Hangman Game 

[Armenian] Սա Python լեզվով գրված դասական «Կախաղան» (Hangman) խաղն է, որն աշխատում է հրամանային տողում (CLI):
Նախագծի գլխավոր նպատակն է ցուցադրել Python-ի հիմնարար գիտելիքները (ցիկլեր, պայմանական օպերատորներ, ցուցակներ)՝ 
քայլ առ քայլ կառուցված տրամաբանությամբ, որը հեշտ ընթեռնելի է և իդեալական է սկսնակների համար:

[English] This is a classic Hangman game built with Python that runs in the command line. The main goal of
this project is to showcase foundational Python programming skills—such as explicit `for` and `while` loops,
conditional structures, and list manipulations. The code is structured logically and step-by-step, making it
perfect for educational purposes.


 Features

* Հիմնարար ծրագրավորման ոճ (Foundational Programming Style): Կոդը գրված է բացահայտ ցիկլերով (`explicit loops`),
  ինչը ցուցադրում է ալգորիթմների աշխատանքի խորքային հասկացողությունը:
* ASCII Արտի ինտեգրում (ASCII Art Integration): Խաղն օգտագործում է տեսողական պատկերներ (`hangman_art.py`),
  որոնք փոխվում են յուրաքանչյուր կորցրած կյանքի հետ:
* Մուտքագրման պաշտպանություն (Input Protection): Խաղացողի ներմուծած տառը ավտոմատ կերպով փոքրատառ է դառնում և
  մաքրվում պատահական բացատներից (`.lower().strip()`), ինչը կանխում է սխալները:
* Բազմակողմանի բառարան (Word Database): Բառերը պատահականության սկզբունքով ներմուծվում են առանձին
  `hangman_words.py` ֆայլից:



File Structure

1. `main.py` - Խաղի գլխավոր կոդը:
2. `hangman_art.py` - Պարունակում է խաղի տարբերանշանը (logo) և կախաղանի 6 փուլերի պատկերները (stages):
3. `hangman_words.py` - Պարունակում է անգլերեն բառերի ցուցակը (word_list):
