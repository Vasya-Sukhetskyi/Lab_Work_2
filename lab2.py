from googletrans import Translator, LANGUAGES

def TransLate(text: str, lang: str):
    """Функція перекладу тексту на задану мову"""
    translator = Translator()
    try:
        
        result = translator.translate(text, dest=lang)
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LangDetect(txt: str):
    """Визначення мови та коефіцієнту довіри"""
    translator = Translator()
    try:
        detected = translator.detect(txt)
        return f"Detected(lang={detected.lang}, confidence={detected.confidence})"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def CodeLang(lang: str):
    """Повертає код мови за назвою або назву за кодом"""
    lang = lang.lower()
    
 
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    
   
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    
    return "Мову не знайдено"


print("=== Лабораторна робота 2 ===")
txt = "Доброго дня. Як справи?"
lang = "en"

print(f"Оригінал: {txt}")
print(LangDetect(txt))
print(f"Переклад на {lang}:")
print(TransLate(txt, lang))

print("-" * 20)
print("Перевірка CodeLang:")
print(f"Код 'uk' -> {CodeLang('uk')}")
print(f"Мова 'English' -> {CodeLang('English')}")