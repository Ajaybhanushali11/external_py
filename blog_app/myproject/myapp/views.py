from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Comment
from .forms import PostForm, CommentForm


# CREATE
def add_post(request):
    form = PostForm(request.POST or None)

    if form.is_valid():
        Post.objects.create(
            title=form.cleaned_data['title'],
            content=form.cleaned_data['content'],
            author_name=form.cleaned_data['author']
        )
        return redirect('post_list')

    return render(request, 'add_post.html', {'form': form})


# READ
def post_list(request):
    posts = Post.objects.all()
    return render(request, 'post_list.html', {'posts': posts})


# DETAIL + COMMENT
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = Comment.objects.filter(post=post)

    form = CommentForm(request.POST or None)

    if form.is_valid():
        Comment.objects.create(
            post=post,
            name=form.cleaned_data['name'],
            comment_text=form.cleaned_data['comment']
        )
        return redirect('post_detail', pk=pk)

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments,+
        'form': form
    })


# UPDATE (simple)
def edit_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        form = PostForm(request.POST)

        if form.is_valid():
            post.title = form.cleaned_data['title']
            post.content = form.cleaned_data['content']
            post.author_name = form.cleaned_data['author']
            post.save()

            return redirect('post_list')
    else:
        form = PostForm(initial={
            'title': post.title,
            'content': post.content,
            'author': post.author_name
        })

    return render(request, 'edit_post.html', {'form': form})

# DELETE
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    return redirect('post_list')