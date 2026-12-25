class City:
    def __init__(self, name):
        self.name = name
        self.buildings = []
        self.roads = []

    def add_building(self, building):
        if building not in self.buildings:
            self.buildings.append(building)
        else:
            print("This building is already added.")

    def add_road(self, road):
        if road not in self.roads:
            self.roads.append(road)
        else:
            print("This road is already added.")

    def display_info(self):
        info = {
            "City": self.name,
            "Roads": len(self.roads),
            "Buildings": len(self.buildings)
        }

        for key, value in info.items():
            print(key, ":", value)

    def display_roads(self):
        print("Roads: ")
        for road in self.roads:
            print(road.name)
        

    def display_buildings(self):
        print("Buildings: ")
        for building in self.buildings:
            print(building.name)