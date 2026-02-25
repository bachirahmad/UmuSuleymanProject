import requests
import random
from datetime import datetime
from django.core.cache import cache


class IslamicAPIService:
    """
    Service pour récupérer hadiths, versets et dou'as depuis des APIs
    """
    
    # URLs des APIs
    HADITH_API = "https://hadithapi.com/public/api/hadiths"
    QURAN_API = "https://api.quran.com/api/v4/verses/random"
    ALQURAN_API = "https://api.alquran.cloud/v1"
    
    @classmethod
    def get_random_hadith(cls, language='fr'):
        """
        Récupère un hadith aléatoire depuis l'API
        
        Args:
            language (str): 'fr' pour français, 'ar' pour arabe
        
        Returns:
            dict: {
                'text': 'Texte du hadith',
                'reference': 'Sahih Bukhari 6015',
                'arabic': 'النص العربي',
                'category': 'sahih_bukhari'
            }
        """
        # Vérifier le cache (pour éviter trop d'appels API)
        cache_key = f'hadith_daily_{datetime.now().date()}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            # Catégories disponibles dans l'API
            books = [
                'sahih-bukhari',
                'sahih-muslim', 
                'abu-dawood',
                'tirmidhi',
                'ibn-e-majah'
            ]
            
            # Choisir un livre aléatoirement
            book = random.choice(books)
            
            # Appeler l'API
            response = requests.get(
                f"https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/{book}.json",
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                hadiths = data.get('hadiths', [])
                
                if hadiths:
                    # Choisir un hadith aléatoire
                    hadith = random.choice(hadiths)
                    
                    result = {
                        'text': hadith.get('text', ''),
                        'reference': f"{data.get('metadata', {}).get('name', book)} {hadith.get('hadithnumber', '')}",
                        'arabic': hadith.get('text', ''),  # L'API peut avoir l'arabe séparément
                        'category': book
                    }
                    
                    # Mettre en cache pour 24h
                    cache.set(cache_key, result, 60*60*24)
                    return result
            
        except Exception as e:
            print(f"Erreur API Hadith: {e}")
        
        # Fallback si l'API ne marche pas
        return cls._get_fallback_hadith()
    
    @classmethod
    def get_random_quran_verse(cls):
        """
        Récupère un verset coranique aléatoire avec traduction française
        
        Returns:
            dict: {
                'arabic': 'النص العربي',
                'translation': 'Traduction française',
                'surah_name': 'Al-Baqara',
                'surah_number': 2,
                'verse_number': 255,
                'reference': 'Sourate 2, Verset 255'
            }
        """
        cache_key = f'quran_verse_daily_{datetime.now().date()}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            # Choisir un verset aléatoire (1-6236 versets dans le Coran)
            random_verse = random.randint(1, 6236)
            
            # Récupérer le verset en arabe
            response_ar = requests.get(
                f"{cls.ALQURAN_API}/ayah/{random_verse}",
                timeout=10
            )
            
            # Récupérer la traduction française
            response_fr = requests.get(
                f"{cls.ALQURAN_API}/ayah/{random_verse}/fr.hamidullah",
                timeout=10
            )
            
            if response_ar.status_code == 200 and response_fr.status_code == 200:
                data_ar = response_ar.json()['data']
                data_fr = response_fr.json()['data']
                
                result = {
                    'arabic': data_ar['text'],
                    'translation': data_fr['text'],
                    'surah_name': data_ar['surah']['englishName'],
                    'surah_number': data_ar['surah']['number'],
                    'verse_number': data_ar['numberInSurah'],
                    'reference': f"Sourate {data_ar['surah']['number']}:{data_ar['numberInSurah']}"
                }
                
                # Cache 24h
                cache.set(cache_key, result, 60*60*24)
                return result
                
        except Exception as e:
            print(f"Erreur API Quran: {e}")
        
        return cls._get_fallback_verse()
    
    @classmethod
    def get_daily_dua(cls):
        """
        Récupère un dou'a (invocation) depuis une liste prédéfinie
        
        Returns:
            dict: {
                'arabic': 'النص العربي',
                'transliteration': 'Translitération',
                'translation': 'Traduction',
                'occasion': 'Au réveil, Avant de manger, etc.'
            }
        """
        # Liste de dou'as communs
        duas = [
            {
                'arabic': 'بِسْمِ اللهِ الرَّحْمٰنِ الرَّحِيْمِ',
                'transliteration': 'Bismillahi ar-Rahmani ar-Rahim',
                'translation': 'Au nom d\'Allah, le Tout Miséricordieux, le Très Miséricordieux',
                'occasion': 'Avant toute action'
            },
            {
                'arabic': 'الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ',
                'transliteration': 'Alhamdulillahi rabbil alamin',
                'translation': 'Louange à Allah, Seigneur des mondes',
                'occasion': 'Après avoir mangé'
            },
            {
                'arabic': 'اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا',
                'transliteration': 'Allahumma inni as\'aluka ilman nafi\'an',
                'translation': 'Ô Allah, je Te demande une science utile',
                'occasion': 'Pour la science'
            },
            {
                'arabic': 'رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الْآخِرَةِ حَسَنَةً',
                'transliteration': 'Rabbana atina fid-dunya hasanatan wa fil-akhirati hasanatan',
                'translation': 'Seigneur, accorde-nous une belle part ici-bas, et une belle part dans l\'au-delà',
                'occasion': 'Invocation générale'
            },
            {
                'arabic': 'اللَّهُمَّ اغْفِرْ لِي وَارْحَمْنِي',
                'transliteration': 'Allahumma ghfir li warhamni',
                'translation': 'Ô Allah, pardonne-moi et fais-moi miséricorde',
                'occasion': 'Demande de pardon'
            },
        ]
        
        # Rotation basée sur le jour
        day_of_year = datetime.now().timetuple().tm_yday
        index = day_of_year % len(duas)
        
        return duas[index]
    
    @classmethod
    def get_prayer_times(cls, city='Kaolack', country='Senegal'):
        """
        Récupère les horaires de prière via API
        
        Returns:
            dict: {
                'fajr': '05:30',
                'dhuhr': '13:15',
                'asr': '16:45',
                'maghrib': '19:00',
                'isha': '20:15'
            }
        """
        cache_key = f'prayer_times_{city}_{datetime.now().date()}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            # API Aladhan pour horaires de prière
            response = requests.get(
                f"http://api.aladhan.com/v1/timingsByCity",
                params={
                    'city': city,
                    'country': country,
                    'method': 2  # Méthode de calcul ISNA
                },
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()['data']['timings']
                
                result = {
                    'fajr': data['Fajr'],
                    'dhuhr': data['Dhuhr'],
                    'asr': data['Asr'],
                    'maghrib': data['Maghrib'],
                    'isha': data['Isha'],
                    'hijri_date': response.json()['data']['date']['hijri']['date']
                }
                
                # Cache 24h
                cache.set(cache_key, result, 60*60*24)
                return result
                
        except Exception as e:
            print(f"Erreur API Prayer Times: {e}")
        
        # Fallback avec horaires par défaut
        return {
            'fajr': '05:30',
            'dhuhr': '13:15',
            'asr': '16:45',
            'maghrib': '19:00',
            'isha': '20:15',
            'hijri_date': 'Rajab 1446'
        }
    
    @staticmethod
    def _get_fallback_hadith():
        """Hadith par défaut si l'API échoue"""
        return {
            'text': 'Les actions ne valent que par les intentions, et chacun n\'aura que ce qu\'il a eu comme intention.',
            'reference': 'Sahih al-Bukhari 1',
            'arabic': 'إِنَّمَا الأَعْمَالُ بِالنِّيَّاتِ',
            'category': 'sahih_bukhari'
        }
    
    @staticmethod
    def _get_fallback_verse():
        """Verset par défaut si l'API échoue"""
        return {
            'arabic': 'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ',
            'translation': 'Au nom d\'Allah, le Tout Miséricordieux, le Très Miséricordieux',
            'surah_name': 'Al-Fatiha',
            'surah_number': 1,
            'verse_number': 1,
            'reference': 'Sourate 1:1'
        }