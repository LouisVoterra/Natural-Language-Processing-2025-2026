# Import Libraries
import instaloader

# Function Create Context
def create_context(username, session_id, csrf_token):
    ctx = instaloader.Instaloader().context
    ctx._session.cookies.set("sessionid", session_id, domain = "https://www.instagram.com/")
    ctx._session.cookies.set("csrftoken", csrf_token, domain = "https://www.instagram.com/")
    ctx.username = username
    ctx._login_status = True
    return ctx

# Function Ambil Komentar
def ambil_komentar(post, max_comments):
    komentar = []
    for i, k in enumerate(post.get_comments(), start = 1):
        if i > max_comments:
            break
        komentar.append({
            "username": k.owner.username, 
            "komentar": k.text
        })
    return komentar

# Function Ambil Media
def ambil_media(post, max_comments):
    if post.typename == "GraphSidecar":
        return [{
            "gambar": node.display_url, 
            "komentar": ambil_komentar(post, max_comments)
        }
        for node in post.get_sidecar_nodes()]
    else:
        url = post.url
        return [{
            "gambar": url, 
            "komentar": ambil_komentar(post, max_comments)
        }]

# Function Crawl Link
def crawl_link_url(ctx, url, max_comments = 10):
    try:
        shortcode = url.split("/")[-2]
        post = instaloader.Post.from_shortcode(ctx, shortcode)
        return ambil_media(post, max_comments)
    except Exception as e:
        return [{
            "gambar": None, 
            "komentar": [f"Error: {e}"]
        }]

# Function Crawl Profile
def crawl_profile(ctx, username, max_posts = 10, max_comments = 10):
    try:
        profile = instaloader.Profile.from_username(ctx, username)
        hasil = []
        for i, post in enumerate(profile.get_posts(), start = 1):
            if i > max_posts:
                break
            hasil.extend(ambil_media(post, max_comments))
        return hasil
    except Exception as e:
        return [{
            "gambar": None, 
            "komentar": [f"Gagal crawl profile: {e}"]
        }]

# Function Crawl Hashtag
def crawl_hashtag(ctx, tag_name, max_posts = 10, max_comments = 10):
    try:
        tag = instaloader.Hashtag.from_name(ctx, tag_name)
        data = tag._node
        hasil, count = [], 0
        for section in data.get("top", {}).get("sections", []):
            medias = (
                section.get("layout_content", {}).get("medias")
                or section.get("layout_content", {}).get("one_by_two_item", {})
                .get("clips", {})
                .get("items", [])
            )
            for m in medias:
                shortcode = (m.get("media") or m).get("code") or m.get("shortcode")
                if not shortcode:
                    continue
                post = instaloader.Post.from_shortcode(ctx, shortcode)
                hasil.extend(ambil_media(post, max_comments))
                count += 1
                if count >= max_posts:
                    return hasil
        return hasil
    except Exception as e:
        return [{
            "gambar": None, 
            "komentar": [f"Error: {e}"]
        }]

# Function Crawl Data
def crawl_data(ctx, mode, keyword):
    if mode == "Link":
        return crawl_link_url(ctx, keyword)
    elif mode == "Profile":
        return crawl_profile(ctx, keyword)
    elif mode == "Hashtag":
        return crawl_hashtag(ctx, keyword)
    return [{
        "gambar": None, 
        "komentar": ["Mode tidak dikenal"]
    }]