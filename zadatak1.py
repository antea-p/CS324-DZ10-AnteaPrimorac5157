import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def input_grades():
    grades_dict = {'Predmet': [], 'Ocjena': []}
    entered_courses = set()

    while True:
        course = input("Unesite šifru predmeta: ")
        if course.lower() == '':
            break

        if course in entered_courses:
            print(f"Predmet {course} je već unesen! Molim, unesite drugi predmet.")
            continue

        while True:
            try:
                grade = int(input("Unesite ocjenu (6-10): "))
                if 6 <= grade <= 10:
                    break
                else:
                    print("Ocjena mora biti između 6 i 10.")
            except ValueError:
                print("Molim, unesite validan broj.")

        grades_dict['Predmet'].append(course)
        grades_dict['Ocjena'].append(grade)
        entered_courses.add(course)

    return pd.DataFrame(grades_dict)


def visualize_and_save_statistics(df, png_filename='Student_izvestaj.png'):
    if len(df) == 0:
        print("Nema podataka za vizualizaciju!")
        return

    grade_counts = df['Ocjena'].value_counts().sort_index()
    course_prefixes = df['Predmet'].str[:2].value_counts()
    running_average = df['Ocjena'].expanding().mean()

    plt.figure(figsize=(12, 8))

    # https://stackoverflow.com/a/41089685
    def make_autopct(values):
        def my_autopct(pct):
            total = sum(values)
            val = int(round(pct*total/100.0))
            return f'{val} ({pct:.1f}%)'
        return my_autopct

    # Gornji lijevi grafikon (pie chart)
    plt.subplot(2, 2, 1)
    plt.pie(grade_counts,
            labels=[f'Ocjena {i}' for i in grade_counts.index],
            autopct=make_autopct(grade_counts),
            colors=plt.cm.Paired(np.linspace(0, 1, len(grade_counts))))
    plt.title('Raspodjela ocjena')

    # Gornji desni grafikon (horizontalne crtice)
    plt.subplot(2, 2, 2)
    course_prefixes.plot(kind='barh',
                         color=plt.cm.Set3(np.linspace(0, 1, len(course_prefixes))))
    plt.title('Broj predmeta po šifri')
    plt.xlabel('Broj predmeta')
    max_courses = course_prefixes.max()
    plt.xticks(range(int(max_courses) + 1))

    # Donji grafikon (linijski)
    plt.subplot(2, 1, 2)
    plt.plot(range(1, len(running_average) + 1),
             running_average, 'b-o', linewidth=2)
    plt.title('Promjena prosjeka')
    plt.xlabel('Položeni predmeti')
    plt.xticks(range(1, len(running_average) + 1))
    plt.ylabel('Prosjek')
    plt.grid(True)
    plt.ylim(5.5, 10.5)

    plt.tight_layout()
    plt.savefig(png_filename)
    plt.show()

def zadatak1():
    dataframe = input_grades()

    if len(dataframe) > 0:
        dataframe.to_csv('Student_izvestaj.csv', index=False)
        print("\nPodaci sačuvani u 'Student_izvestaj.csv'")

        visualize_and_save_statistics(dataframe)
    else:
        print("Program završen bez unetih podataka.")


if __name__ == "__main__":
    zadatak1()