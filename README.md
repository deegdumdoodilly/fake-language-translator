# fake-language-translator
A little python script to help you make up a language. Americans will do literally anything besides learn Spanish.

# Installation 
Runs on any modern python, which you can install here: https://www.python.org/downloads/ 
After that, just download the file and run `python translator.py`
Note that whatever directory you run this is also where it will store its dictionaries

# How it works
Ever wanted to make up a language on the fly (maybe for a tabletop game or a story?) but wanted your vocabulary to remain consistent? Ever read or watched Project Hail Mary? That’s what this is!

You type in a sentence, and the program will attempt to translate it into your language using everything you’ve given it so far. When it sees a new word, it will ask you to provide a translation for it. But if you’ve translated that word before, it’ll remember and use that translation!

If you’re coming up with a translation, the program will also show you how you’ve translated similar words in the past. For example, if you’ve already told it the word for `bathe`, it will remind you of how you translated that word when it’s time to create translations for `bathtub` or `bathing`.

It has a few other features which the program itself will explain, such as editing your dictionary and switching between languages.

# Tips

Avoid using punctuation and capitalization! The program is case sensitive and considers a word to be anything surrounded by a space, so `could,` is a different word from `could`, and `Mark` is different from `mark`. This is so that you can define contractions and possessives, and so you can distinguish proper and common nouns. 

As a general rule of thumb, type your sentences into the program in all lower case and without internal or terminal punctuation, but still use apostrophes, hyphens, and capital letters for names. 

# Under the hood

All the dictionaries are stored as simple csv files, named after the language they represent. 

The similar word search ranks its options based on the size of the longest common substring between itself and the word its being compared with. I went with this method just because, rather than correcting for typos, the statistic should measure how similarly two words are constructed. This helps most notably with compound words, but also will always catch possessives, prefixed/affixed words, etc.

# Limitations

This is a very simple implementation of a translator!! It makes no account for syntax or homographs and is fundamentally just a word for word cipher. Shake up the word ordering and learn some linguistics if you want to augment this tool’s very transliterated sentences.