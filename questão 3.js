let livrosEmprestados = 3;
let diasDeAtraso = 0;

if (livrosEmprestados < 3 && diasDeAtraso === 0) {
  console.log("Empréstimo autorizado");
} else {
  console.log("Empréstimo bloqueado");
}

//Testar com 2 livros e depois com 3.