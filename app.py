from flask import Flask, render_template_string

app = Flask(__name__)

html_page = """
<!DOCTYPE html>
<html>
<head>
<title>Campus Companion</title>

<style>

body{
font-family: Arial;
margin:0;
background: linear-gradient(120deg,#84fab0,#8fd3f4);
}

header{
text-align:center;
padding:20px;
color:white;
}

nav{
text-align:center;
background:white;
padding:10px;
}

nav a{
margin:15px;
text-decoration:none;
font-weight:bold;
color:#333;
}

section{
padding:30px;
text-align:center;
}

.card{
background:white;
padding:15px;
margin:10px;
border-radius:10px;
box-shadow:0 4px 10px rgba(0,0,0,0.1);
display:inline-block;
width:200px;
}

table{
background:white;
border-collapse:collapse;
margin:auto;
}

table, th, td{
border:1px solid gray;
padding:10px;
}

button{
padding:10px 20px;
font-size:16px;
background:#333;
color:white;
border:none;
border-radius:5px;
cursor:pointer;
}

#quote{
margin-top:15px;
font-size:18px;
font-weight:bold;
}

</style>

</head>

<body>

<header>
<h1>Campus Companion</h1>
<p>Your Student Dashboard</p>
</header>

<nav>
<a href="#lectures">Lectures</a>
<a href="#notices">Notices</a>
<a href="#library">Library</a>
<a href="#fees">Fees</a>
<a href="#motivation">Motivation</a>
</nav>

<section id="lectures">
<h2>Today's Lectures</h2>

<div class="card">
<h3>Cloud Computing</h3>
<p>Teacher: Mr. Sharma</p>
<p>Room: 204</p>
</div>

<div class="card">
<h3>Python Programming</h3>
<p>Teacher: Ms. Kaur</p>
<p>Room: 108</p>
</div>

<div class="card">
<h3>Networking</h3>
<p>Teacher: Mr. Singh</p>
<p>Room: 305</p>
</div>

</section>

<section id="notices">
<h2>Daily Notices</h2>

<ul>
<li>Cloud assignment due Friday</li>
<li>Library closed Sunday</li>
<li>AWS workshop tomorrow</li>
</ul>

</section>

<section id="library">
<h2>Library Corner</h2>

<div class="card">
<h3>Python Crash Course</h3>
<p>Beginner friendly coding book</p>
</div>

<div class="card">
<h3>AWS Basics</h3>
<p>Learn cloud computing</p>
</div>

<div class="card">
<h3>Networking Fundamentals</h3>
<p>Understand networks easily</p>
</div>

</section>

<section id="fees">

<h2>Fee Information</h2>

<table>
<tr>
<th>Course</th>
<th>Semester Fee</th>
</tr>

<tr>
<td>BCA</td>
<td>₹35,000</td>
</tr>

<tr>
<td>B.Tech</td>
<td>₹60,000</td>
</tr>

<tr>
<td>BBA</td>
<td>₹30,000</td>
</tr>

</table>

</section>

<section id="motivation">

<h2>Motivation Corner</h2>

<button onclick="showQuote()">Get Motivation</button>

<p id="quote"></p>

</section>

<script>

function showQuote(){

let quotes = [
"Success starts with self discipline.",
"Study now shine later.",
"Dream big and work hard.",
"Small progress is still progress.",
"Your future is created by what you do today."
];

let random = quotes[Math.floor(Math.random()*quotes.length)];

document.getElementById("quote").innerText = random;

}

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_page)

if __name__ == "__main__":
    app.run(debug=True)