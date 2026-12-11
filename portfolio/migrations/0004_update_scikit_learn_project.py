from django.db import migrations


def update_scikit_learn_project(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    project_model.objects.using(schema_editor.connection.alias).filter(
        slug="scikit-learn-video-game-ratings",
    ).update(
        title="Handwritten Digits Explorer — scikit-learn",
        summary="A Python program that explores scikit-learn’s 1,797 labeled handwritten digit images and displays the first 24 in a grid.",
        business_problem=(
            "Businesses that process handwritten forms can reduce manual data entry by converting handwritten numbers to digital data. "
            "This program supports an early step by helping a team inspect labeled examples before building a digit recognition model."
        ),
        tools_used=(
            "Python runs the program.\n"
            "scikit-learn provides the labeled handwritten digits dataset.\n"
            "Matplotlib displays and saves the image grid."
        ),
        key_features=(
            "Loads 1,797 handwritten digit images and prints basic dataset information. "
            "Displays the first 24 images with their correct labels and can save the grid as an image file. "
            "The program is for inspecting the dataset. It does not read new forms or predict digits."
        ),
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0003_allow_partial_case_studies")]
    operations = [migrations.RunPython(update_scikit_learn_project)]
