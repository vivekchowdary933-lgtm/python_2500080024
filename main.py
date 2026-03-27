from vpython import *

# Scene setup
scene.title = "3D Smart Eco Village"
scene.background = color.cyan
scene.width = 800
scene.height = 600

# Ground
ground = box(pos=vector(0,-0.5,0), size=vector(50,1,50), color=color.green)

# Road
road = box(pos=vector(0,0.01,0), size=vector(50,0.1,5), color=color.gray(0.5))

# Function to create house
def create_house(x,z):
    base = box(pos=vector(x,1,z), size=vector(4,2,4), color=color.red)
    roof = pyramid(pos=vector(x,3,z), size=vector(5,2,5), color=color.orange)

# Create Houses
create_house(-10,10)
create_house(0,10)
create_house(10,10)

# School
school = box(pos=vector(-15,1,-10), size=vector(6,3,6), color=color.blue)
label(pos=vector(-15,4,-10), text="School", height=10)

# Hospital
hospital = box(pos=vector(15,1,-10), size=vector(6,3,6), color=color.white)
label(pos=vector(15,4,-10), text="Hospital", height=10)

# Pond
pond = cylinder(pos=vector(0,0.1,-15), axis=vector(0,0.2,0), radius=5, color=color.blue)

# Trees
def create_tree(x,z):
    trunk = cylinder(pos=vector(x,0,z), axis=vector(0,2,0), radius=0.5, color=color.orange)
    leaves = sphere(pos=vector(x,3,z), radius=2, color=color.green)

create_tree(-20,15)
create_tree(20,15)
create_tree(-20,-5)
create_tree(20,-5)

# Sun
sun = sphere(pos=vector(0,30,0), radius=3, color=color.yellow, emissive=True)

# Animation Loop (Rotating Sun)
while True:
    rate(30)
    sun.rotate(angle=0.01, axis=vector(0,1,0))