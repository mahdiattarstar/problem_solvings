# مثال از دیکشنری تو در تو
students = {
    "Ali": {
        "age": 20,
        "major": "Computer Science",
        "grades": {
            "Math": 90,
            "Physics": 85,
            "Chemistry": 92
        }
    },
    "Sara": {
        "age": 22,
        "major": "Mathematics",
        "grades": {
            "Math": 95,
            "Physics": 89,
            "Chemistry": 88
        }
    }
}

# پیمایش در دیکشنری اصلی
for student,info in students.items():
    print(f"Student: {student}")
    for key, value in info.items():
        if isinstance(value, dict):  # اگر مقدار یک دیکشنری بود
            print(f"  {key}:")
            for subject, grade in value.items():
                print(f"    {subject}: {grade}")
        else:
            print(f"  {key}: {value}")

