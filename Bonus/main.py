from Bonus.spider import Spider
from Bonus.cat import Cat
from Bonus.fish import Fish


spider = Spider()
cat1 = Cat("Mitsi")
cat2 = Cat()
fish = Fish()

print("----- Spider -----")
spider.walk()
spider.eat()
print(spider.legs)

print("----- Cat with name -----")
print(cat1.getName())
cat1.setName("Tom")
print(cat1.getName())
cat1.walk()
cat1.play()
cat1.eat()
print(cat1.legs)

print("----- Cat without name -----")
print(cat2.getName())
cat2.setName("Kitty")
print(cat2.getName())

print("----- Fish -----")
print(fish.getName())
fish.setName("Nemo")
print(fish.getName())
fish.walk()
fish.play()
fish.eat()
print(fish.legs)