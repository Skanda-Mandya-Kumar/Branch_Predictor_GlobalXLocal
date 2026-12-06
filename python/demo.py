from predictor import Predictor
for mode in ("bimodal","local","global","gshare","tournament"):
    p=Predictor(mode); correct=0
    for i in range(1000):
        actual=i%4!=3; x=p.predict(0x100)
        correct+=x.taken==actual; p.update(x,actual)
    print(f"{mode},{correct},1000")
