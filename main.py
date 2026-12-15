import city
from roads import Road
from building import Building

city_sm = city.City("Smartville")

high_street = Road("High Street", "2.5 km", "18 m")
market_street = Road("Market Street", "1.8 km", "14 m")
garden_road = Road("Garden Road", "1.6 km", "14 m")
green_street = Road("Green Street", "1.5 km", "12 m")
river_road = Road("River Road", "2 km", "12 m")
little_street = Road("Little Street", "0.7 km", "8 m")

roads = [high_street, market_street, garden_road, green_street, river_road, little_street]
for road in roads:
    city_sm.add_road(road)

hospital = Building("Hospital", "Public", little_street, 12)
camera = Building("Camera Shop", "Commercial", high_street, 14)
cloth = Building("Clothes Shop", "Commercial", high_street, 10)
toy = Building("Toy Shop", "Commercial", high_street, 13)
ice = Building("Ice Cream", "Commercial", high_street, 2)
shop = Building("Shopping Center", "Commercial", high_street, 11)
home1 = Building("House", "Residential", high_street, 1)
theatre = Building("Theatre", "Commercial", garden_road, 5)
book = Building("Book Shop", "Commercial", river_road, 9)
library = Building("Library", "Public", garden_road, 7)
school = Building("School", "Public", green_street, 4)
sport = Building("Sports Centre", "Public", green_street, 6)
home2 = Building("House", "Residential", green_street, 8)
shop2 = Building("Shop", "Commercial", market_street, 3)
bank = Building("Bank", "Commercial", high_street, 15)
cinema = Building("Cinema", "Commercial", market_street, 16)
post = Building("Post Office", "Public", garden_road, 17)
home3 = Building("House", "Residential", garden_road, 18)

buildings = [hospital, camera, cloth, toy, ice, 
        shop, home1, theatre, book, library,
        school, sport, home2, shop2, bank,
        cinema, post, home3]
for building in buildings:
    city_sm.add_building(building)


city_sm.add_building(hospital)
city_sm.display_info()
city_sm.display_roads()
city_sm.display_buildings()