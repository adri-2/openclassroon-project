/**
 *
 * @param {{title:string, body:string}} post
 * @return {HTMLElement}
 */
function createArticle(post) {
  const article = document.createElement("article");
  article.innerHTML = `
    <h2>${post.title}</h2>
    <p>${post.body}</p>
    `;
  return article;
}

async function main() {
  const app = document.querySelector("#app");
  const loader = document.createElement("p");
  loader.innerText = "Chargement...";
  app.append(loader);
  try {
    const r = await fetch(
      "https://jsonplaceholder.typicode.com/posts? limit=5",
      {
        headers: {
          Accept: "application/json",
        },
      }
    );
    if (!r.ok) {
      throw new Error("Error serveur");
    }
    const posts = await r.json();
    loader.remove();
    for (let post of posts) {
      app.append(createArticle(post));
    }
  } catch (e) {
    loader.innerText = "Impossible de charger";
    loader.style.color = "red";
    console.log(e);
    return;
  }
}

main();
// // console.log(document.querySelector("#hello"));
// const ul = document.querySelector("ul");
// const li = document.querySelector("ul li:first-child");
// // var h = "u";
// // console.log(());
// // li.innerHTML = "heb";
// console.log("//////");
// // li.setAttribute("hidden", "hidden");
// console.log(li.innerText);
// li.classList.remove("red");
// li.style.color = "blue";
// console.log(getComputedStyle(li).color);

// const newLi = document.createElement("li");

// newLi.innerHTML = "bonjour les gens";

// document.querySelector("ul").appendChild(newLi);

// const newDiv = document.createElement("div");

// newDiv.innerHTML = "div bonjour";
// newDiv.style.background = "blue";
// ul.insertAdjacentElement("beforebegin", newDiv);
// window.a = ul.children;
