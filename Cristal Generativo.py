import py5

cristal_shape = None
def setup():

    py5.size(800,800,py5.P3D)
    global cristal_shape

    cristal_shape = gerar_cristal()

def draw():
    py5.background(10)
    py5.ambient_light(30,30,60)

    py5.point_light(255, 0, 150, 400, -400, 200)
    py5.point_light(0, 255, 255, -400, 400, 200)


    py5.light_specular(255,255,255)
    py5.specular(255,255,255)
    py5.specular(255)
    py5.shininess(15.0)

    py5.translate(py5.width/2.0,py5.height/2.0)
    py5.rotate_y(py5.frame_count * 0.01)
    py5.rotate_x(py5.frame_count * 0.01)

    if py5.is_mouse_pressed:
        py5.scale(1.2)

    py5.shape(cristal_shape)

def gerar_cristal():
    geometria = py5.create_shape()
    geometria.begin_shape(py5.TRIANGLE_FAN)

    geometria.fill(100,200,255,180)
    geometria.stroke(255,255,255,150)
    geometria.stroke_weight(1)

    lados = int(py5.random(6,12))
    altura = py5.random(200,350)
    raio_base = py5.random(80,120)

    geometria.vertex(0, -altura/2, 0)

    for i in range(lados + 1):
        angulo = py5.remap(i,0,lados,0,py5.TWO_PI)

        r = raio_base * py5.random(0.7,1.3)
        x = py5.cos(angulo) * r
        z = py5.sin(angulo) * r

        geometria.vertex(x, altura/2, z)

    geometria.end_shape()
    return geometria

if __name__ == '__main__':
    py5.run_sketch()