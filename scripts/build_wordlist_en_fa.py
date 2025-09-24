from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt


def build_entries() -> list[tuple[str, str]]:
    """Return list of (English, Persian) entries for the given page."""
    entries: list[tuple[str, str]] = [
        ("ATM", "دستگاه خودپرداز"),
        ("abbreviation", "مخفف"),
        ("absolutely", "کاملاً"),
        ("abstract", "انتزاعی؛ چکیده"),
        ("academic", "دانشگاهی"),
        ("accelerate", "شتاب دادن؛ سرعت گرفتن"),
        ("accelerator", "پدال گاز؛ شتاب‌دهنده"),
        ("acceptable", "قابل قبول"),
        ("access", "دسترسی"),
        ("accessory", "لوازم جانبی"),
        ("accident", "تصادف؛ حادثه"),
        ("accurate", "دقیق"),
        ("accurately", "به‌طور دقیق"),
        ("accuse", "متهم کردن"),
        ("accused", "متهم"),
        ("achieve", "به‌دست آوردن؛ دست یافتن"),
        ("achievement", "دستاورد"),
        ("acknowledge", "اذعان/تأیید کردن"),
        ("acknowledgement", "تأیید دریافت؛ قدردانی"),
        ("actually", "در واقع"),
        ("ad (advertisement)", "آگهی"),
        ("adapt", "تطبیق دادن؛ اقتباس کردن"),
        ("add", "افزودن"),
        ("in addition", "علاوه بر این"),
        ("adequate", "کافی؛ مناسب"),
        ("admiration", "تحسین"),
        ("admire", "تحسین کردن"),
        ("admit", "پذیرفتن؛ اقرار کردن"),
        ("adopt", "پذیرفتن؛ به فرزندی گرفتن"),
        ("adore", "ستایش کردن؛ خیلی دوست داشتن"),
        ("in advance", "از پیش"),
        ("advantage", "مزیت"),
        ("take advantage of", "از ... بهره‌برداری کردن"),
        ("advert", "آگهی"),
        ("advertise", "تبلیغ کردن"),
        ("advertising", "تبلیغات"),
        ("advice", "توصیه؛ نصیحت"),
        ("advise", "توصیه/نصحیت کردن"),
        ("I'm afraid ...", "متأسفانه / می‌ترسم که …"),
        ("I'm afraid not / so", "متأسفانه نه / بله"),
        ("affect", "تحت تأثیر قرار دادن"),
        ("afford", "استطاعت داشتن"),
        ("after a while", "بعد از مدتی"),
        ("against", "علیه؛ مخالف"),
        ("against the law", "خلاف قانون"),
        ("aggression", "پرخاشگری"),
        ("aggressive", "تهاجمی"),
        ("ahead", "جلو؛ پیش"),
        ("aid (n, v)", "کمک؛ کمک کردن"),
        ("AIDS", "ایدز"),
        ("aim (n, v)", "هدف؛ هدف گرفتن"),
        ("aircraft", "هواپیما"),
        ("alarm (n)", "زنگ هشدار"),
        ("alarmed", "نگران/هراسان"),
        ("alarming", "نگران‌کننده"),
        ("album (music)", "آلبوم موسیقی"),
        ("album (photo)", "آلبوم عکس"),
        ("alcoholic", "الکلی"),
        ("alike", "شبیه"),
        ("alive", "زنده"),
        ("all over", "سراسر؛ همه‌جا"),
        ("all over the world", "در سراسر جهان"),
        ("all the best", "بهترین آرزوها"),
        ("all the same", "با این حال؛ فرقی نمی‌کند"),
        ("allergic", "آلرژیک"),
        ("allergy", "آلرژی؛ حساسیت"),
        ("allowed", "مجاز"),
        ("allow", "اجازه دادن"),
        ("ally", "متحد"),
        ("aloud", "با صدای بلند"),
        ("alphabet", "الفبا"),
        ("alphabetical", "الفبایی"),
        ("already", "قبلاً"),
        ("alter", "تغییر دادن"),
        ("alternative", "جایگزین"),
        ("although", "اگرچه"),
        ("amateur", "آماتور؛ غیرحرفه‌ای"),
        ("amateur photographer", "عکاس آماتور"),
        ("amazing", "شگفت‌انگیز"),
        ("amazed", "شگفت‌زده"),
        ("ambition", "جاه‌طلبی؛ آرزو"),
        ("ambitious", "جاه‌طلب"),
        ("among", "در میان"),
        ("amongst", "در میان"),
        ("amount", "مقدار؛ مبلغ"),
        ("amused", "سرگرم/خوشحال‌شده"),
        ("amusing", "سرگرم‌کننده"),
        ("analyse", "تحلیل کردن"),
        ("analysis", "تحلیل"),
        ("ancestor", "نیا؛ جد"),
        ("anniversary", "سالگرد"),
        ("announce", "اعلام کردن"),
        ("announcement", "اعلان؛ اطلاعیه"),
        ("annual", "سالانه"),
        ("antisocial", "ضداجتماعی"),
        ("anxious", "نگران؛ مشتاق"),
        ("apart", "جدا؛ جدا از هم"),
        ("apartment", "آپارتمان"),
        ("apostrophe", "نشانهٔ آپوستروف (')"),
        ("appalling", "وحشتناک؛ تکان‌دهنده"),
        ("apparently", "ظاهراً"),
        ("appeal", "درخواست/فرجام‌خواهی؛ جذابیت"),
        ("appear", "ظاهر شدن"),
        ("appearance", "ظاهر"),
        ("applaud", "دست زدن؛ تشویق کردن"),
        ("appliance", "لوازم خانگی/برقی"),
        ("appointment", "قرار ملاقات؛ نوبت"),
        ("appreciate", "قدردان می‌شوم اگر…"),
        ("approach", "نزدیک شدن؛ رویکرد"),
        ("appropriate", "مناسب"),
        ("approve", "تأیید کردن"),
        ("approximately", "تقریباً"),
        ("apricot", "زردآلو"),
        ("area", "ناحیه؛ منطقه"),
        ("argue", "بحث/استدلال کردن"),
        ("argument", "بحث؛ مشاجره"),
        ("army", "ارتش"),
        ("arrange", "مرتب/ترتیب دادن؛ تنظیم کردن"),
        ("arrangements", "ترتیبات؛ هماهنگی‌ها"),
        ("arrest", "دستگیر کردن؛ بازداشت"),
        ("arrogance", "تکبر"),
        ("arrogant", "متکبر"),
        ("arthritis", "التهابِ مفصل؛ آرتریت"),
        ("arthritic", "مبتلا به آرتروز/مفصلی"),
        ("article", "مقاله؛ کالا؛ بند"),
        ("artificial", "مصنوعی"),
        ("artist", "هنرمند"),
        ("as", "به‌عنوان؛ همان‌طور که"),
    ]
    return entries


def build_docx(output_path: str) -> None:
    document = Document()
    document.core_properties.title = "Word list page – EN to FA"
    document.add_heading("Word list (EN | FA)", level=1)

    table = document.add_table(rows=1, cols=2)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "English"
    hdr_cells[1].text = "فارسی"
    hdr_cells[0].paragraphs[0].runs[0].font.bold = True
    hdr_cells[1].paragraphs[0].runs[0].font.bold = True

    for en, fa in build_entries():
        row_cells = table.add_row().cells
        row_cells[0].text = en
        row_cells[1].text = fa
        # Align Persian column to the right for readability
        for para in row_cells[1].paragraphs:
            para.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    # Slightly increase base font size
    for paragraph in document.paragraphs:
        for run in paragraph.runs:
            run.font.size = Pt(11)

    document.save(output_path)


if __name__ == "__main__":
    output = "/workspace/wordlist_page233_en_fa.docx"
    build_docx(output)
    print(output)

