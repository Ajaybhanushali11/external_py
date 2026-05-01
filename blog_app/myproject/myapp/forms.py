from django import forms

class PostForm(forms.Form):
    title= forms.CharField(max_length=1000)
    content =forms.CharField(widget=forms.Textarea)
    author = forms.CharField(max_length=100)


class CommentForm(forms.Form):
    name= forms.CharField(max_length=100)
    comment = forms.CharField(widget= forms.Textarea)