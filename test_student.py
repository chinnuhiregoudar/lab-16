from student import student_details

def test_student_details():
    result = student_details("Aproova", "01FE25BCA287",
                             "KLE Tech", "Hubli")

    expected = ("Name: Aproova\n"
                "USN: 01FE25BCA287\n"
                "College: KLE Tech\n"
                "City: Hubli")

    assert result == expected