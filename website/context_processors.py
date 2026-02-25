from .services.islamic_api import IslamicAPIService


def islamic_content(request):
    """
    Ajoute automatiquement hadith, verset et dou'a à toutes les pages
    """
    return {
        'daily_hadith': IslamicAPIService.get_random_hadith(),
        'daily_verse': IslamicAPIService.get_random_quran_verse(),
        'daily_dua': IslamicAPIService.get_daily_dua(),
        'prayer_times': IslamicAPIService.get_prayer_times(),
    }