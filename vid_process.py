<html>
<title> video Processing </title>

<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">
<link rel="stylesheet" href="{{url_for('static', filename='style.css')}}">

<body><br>


<h1>Video Processing</h1><hr>

<form method="post", action="/", enctype="multipart/form-data"><br><br>

    <h2>Select a Video File to Upload and Convert it into a Black and White Video</h2>

    <input class="btn btn-primary btn-lg", type="file", name="file">

    <input class="btn btn-success btn-lg", type="submit", value="Submit">

</form><br>

<video autoplay="autoplay", controls="controls">
    <source src="{{ url_for('display_video, filename=filename') }}", type="video/mp4"></source>

</video><br>

</body>
</html>