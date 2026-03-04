document.addEventListener('DOMContentLoaded', () => {

    let userid = document.querySelector('#currentuser').innerHTML;
    let profileid = document.querySelector('#profileid').innerHTML;

    fetch(`/checkfollow/${userid}/${profileid}`)
    .then(response => response.json())
    .then(follow => {
        if (follow.status === true) {
            document.querySelector('#follow').style.display = 'none';
            document.querySelector('#unfollow').style.display = 'inline-block';
        }
        else {
            document.querySelector('#follow').style.display = 'inline-block';
            document.querySelector('#unfollow').style.display = 'none';
        }
    })

    document.querySelector('#follow').addEventListener('click', () => {
        fetch(`/follow/${userid}/${profileid}`)
        .then(response => response.json())
        .then(follow => {
            document.querySelector('#followers_count').innerHTML = follow.num_followers
            document.querySelector('#follow').style.display = 'none';
            document.querySelector('#unfollow').style.display = 'inline-block';
        })
    });

    document.querySelector('#unfollow').addEventListener('click', () => {
        fetch(`/unfollow/${userid}/${profileid}`)
        .then(response => response.json())
        .then(follow => {
            document.querySelector('#followers_count').innerHTML = follow.num_followers
            document.querySelector('#follow').style.display = 'inline-block';
            document.querySelector('#unfollow').style.display = 'none';
        })
    }); 

    const post = document.querySelectorAll('.post')
    post.forEach((post) => {
        let id = post.dataset.id
        let user = document.querySelector('#currentusername').innerHTML
        fetch(`/checklike/${user}/${id}`)
        .then(response => response.json())
        .then(like => {
            if (like.liked == true) {
                document.querySelector(`#post-unlike-${id}`).style.display = 'inline-block';
                document.querySelector(`#post-like-${id}`).style.display = 'none';
            }
            else {
                document.querySelector(`#post-unlike-${id}`).style.display = 'none';
                document.querySelector(`#post-like-${id}`).style.display = 'inline-block';  
            }
        });
    });
    
    const unlikebutton = document.querySelectorAll('.unlike')
    unlikebutton.forEach((button) => {
        button.addEventListener('click', () => {
            id = button.dataset.id;
            unlike(id);
            document.querySelector(`#post-unlike-${id}`).style.display = 'none';
            document.querySelector(`#post-like-${id}`).style.display = 'inline-block';  
        });
    });

    const likebutton = document.querySelectorAll('.like')
    likebutton.forEach((button) => {
        button.addEventListener('click', () => {
            let id = button.dataset.id;
            like(id);
            document.querySelector(`#post-unlike-${id}`).style.display = 'inline-block';
            document.querySelector(`#post-like-${id}`).style.display = 'none';  
        });
    });

    const comment_button = document.querySelectorAll('.comment')
    comment_button.forEach((button) => {
        button.addEventListener('click', () => {
            let id = button.dataset.id;
            let username = document.querySelector(`#comment-username-${id}`).value;
            let text = document.querySelector(`#comment-${id}`).value;

            fetch('/comment', {
                method: 'POST',
                body: JSON.stringify({
                    text: text,
                    username: username,
                    post: id
                })
            })
            .then(response => response.json())
            .then(data => {
                console.log(data);
            })
            document.querySelector(`#comment-${id}`).value = "";
            const element = document.createElement('div');
            element.innerHTML = `<b>@${username}</b> ${text}`;
            document.querySelector(`#comments-${id}`).append(element);
        });
    });

    fetch(`/show_commentp/${document.querySelector('#profileid').innerHTML}`)
    .then(response => response.json())
    .then(comments => {
        console.log(comments);
        for (let i in comments) {
            console.log(comments[i]);
            const element = document.createElement('div')
            element.innerHTML = `<b><a href="/profile/${comments[i].user}">@${comments[i].user}</a></b> ${comments[i].text}`
            document.querySelector(`#comments-${comments[i].post}`).append(element);
        }
    })

    const dbutton = document.querySelectorAll('.delete_button')
    dbutton.forEach((button) => {
        button.addEventListener('click', () => {
            let id = button.dataset.id;
            let username = document.querySelector(`#post-username-${id}`).innerHTML;
            fetch(`/delete/${id}/${username}`)
            let post = document.querySelector(`#post-${id}`);
            post.classList.add('delete_post');
            setTimeout(function() {
                post.remove();
            }, 2000);
        });
    });

});

function like(id) {
    fetch(`/like/${document.querySelector('#currentusername').innerHTML}/${id}`)
    .then(response => response.json())
    .then(post => {
        document.querySelector(`#post-likes-count-${id}`).innerHTML = post.likes;
    }) 
}

function unlike(id) {
    fetch(`/unlike/${document.querySelector('#currentusername').innerHTML}/${id}`)
    .then(response => response.json())
    .then(post => {
        document.querySelector(`#post-likes-count-${id}`).innerHTML = post.likes;
    })
}