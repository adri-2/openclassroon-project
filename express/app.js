import { open, watch, readdir } from "node:fs/promises";
// const file = await open("demo.txt", "a");
// file.write("+bon");
// file.close();
// const watcher = watch("./");
// for await (const event of watcher) {
//   console.log(event);
// }
const files = await readdir("./", { withFileTypes: true });
console.log(files);
for (const file of files) {
  console.log(file);
}
