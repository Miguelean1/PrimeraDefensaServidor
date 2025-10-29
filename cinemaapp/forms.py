from django import forms

from cinemaapp.models import Movie


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = "__all__"

    #rellenamos nuestras labels con lo que ponga en el enunciado

        labels = {
            "title": "Title of the movie",
            "synopsis": "Short plot summary",
            "genre": "Movie genre",
            "director": "Director's full name",
            "release_year": "Year of release",
            "duration": "Duration (in minutes)",
            "release_date": "Release date",
            "announcement_date": "Announcement date",
            "has_subtitles": "Has subtitles",
            "subtitles_language": "Subtitles language",
            "imdb": "IMDB URL",
            "rating": "Average rating (0-10)",
        }

            #widgets para manejar tema fechas

        widgets = {
            "synopsis": forms.Textarea(),
            "release_date": forms.DateInput(attrs={"type": "date"}),
            "announcement_date": forms.DateInput(attrs={"type": "date"}),
        }

            #mensajitos de error personalizados 
            
        error_messages = {
            "title": {
                "max_length": "The title of the movie must not be more than 100 characters long",
                "required": "The title of the movie is required",
            },
            "synopsis": {
                "max_length": "The synopsis must not be more than 1000 characters long",
                "required": "The synopsis is required",
            },
            "genre": {
                "max_length": "The genre must not be more than 20 characters long",
                "required": "The genre of the movie is required",
            },
            "director": {
                "max_length": "The director's name must not be more than 100 characters long",
                "required": "The director's name is required",
            },
            "release_year": {
                "min_value": "The year of release must not be earlier than 1900",
                "required": "The year of release is required",
            },
            "duration": {
                "min_value": "The duration must be between 1 and 500 minutes",
                "max_value": "The duration must be between 1 and 500 minutes",
                "required": "The duration is required",
            },
            "release_date": {
                "required": "The release date is required",
            },
            "announcement_date": {
                "required": "The announcement date is required",
            },
            "has_subtitles": {
                "required": "Please specify if the movie has subtitles",
            },
            "subtitles_language": {
                "required": "Please specify a language",
            },
            "rating": {
                "min_value": "The average rating must be between 0,0 and 10,0",
                "max_value": "The average rating must be between 0,0 and 10,0",
            },
        }