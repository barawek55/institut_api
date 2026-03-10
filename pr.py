from fastapi import FastAPI,Query
import random
import math

app = FastAPI()

@app.get("/about")
def about():
    return {
        "Fname":"Маслова",
        "Lname":"Ксения",
        "Mname":"Сергеевна",
        "group":"Т-333901-ИСТ",
        "course":"3",
        "Vuz":"НТИ (филиал) УрФУ",
        "GTH":"https://github.com/barawek55"
    }


@app.get("/rnd")
def rnd(min: int = 1, max: int = 100):
    
    if(min >= max):
        return{ 
        "error":"(Ошибка ввода данных. Минимальное число больше или равно максимальному)"
    }

    random_number = random.randint(min,max)

    return {
        "Случайное число": f"{random_number}"
    }



@app.get("/t_square")
def t_square(a: int=Query(gt=0), b: int=Query(gt=0), c: int=Query(gt=0)):
    if a + b <= c or a + c <= b or b + c <= a:
        return{
            "error":"(Такого треугольника не существует.)"
        }
    P = a + b + c
    return {
        "P = " : f"{P}",
        "S = " : f"{math.sqrt(P*(P-a)*(P-b)*(P-c))}"
    }


@app.get("/convert/{from_unit}/{to_unit}/{value}")
def convert(from_unit: str, to_unit: str, value: float):
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()
    valuesForValidation = ["celsius", "fahrenheit"]
    result = None
    
    if from_unit not in valuesForValidation or to_unit not in valuesForValidation:
        return{
            "error":"(Ошибка ввода данных. Неверный формат данных.)"
        }
    
    if from_unit == "celsius" and to_unit == "fahrenheit":
        result = (value * 9/5) + 32
    elif from_unit == "fahrenheit" and to_unit == "celsius":
        result = (value - 32) * 5/9
    else:
        result = value
        
    return {
        "from_unit": from_unit,
        "to_unit": to_unit,
        "value": value,
        "result": result
    }
    