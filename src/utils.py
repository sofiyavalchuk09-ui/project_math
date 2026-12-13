
import math


def distance_km(a, b):
    """Обчислює відстань між двома точками в кілометрах"""
    lon1, lat1 = a
    lon2, lat2 = b

    lat1 = math.radians(lat1)
    lat2 = math.radians(lat2)

    d_lat = lat2 - lat1                   #різниця широт
    d_lon = math.radians(lon2 - lon1)     #різниця довгот

    #сама формула гаверсинусів
    #h - проміжне значення формули
    #c - центральний кут між точками в радіанах
    #6371 - середній радіус Землі в кілометрах
    
    h = (
        math.sin(d_lat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(d_lon / 2) ** 2
    )

    c = 2 * math.asin(math.sqrt(min(1, max(0, h))))

    return 6371 * c
