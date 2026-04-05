from googletrans import Translator 
text="Hi, Are you feeeling good today?"
translator = Translator()
translated = translator.translate(text, src='en', dest='malayalam')
print("Malayalam Translation: ", translated.text)



#py -3.12 -m pip install googletrans==4.0.0-rc1
# py -3.12 texttranslation.py