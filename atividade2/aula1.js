console.log("Programa JS");
alert("Olá mundo");

let nome = prompt("informe seu nome: ");

let nota1 = parseFloat(prompt("Digite sua primeira nota: "));
let nota2 = parseFloat(prompt("Digite sua segunda nota: "));
let nota3 = parseFloat(prompt("Digite sua terceira nota: "));

const media = (nota1 + nota2 + nota3) / 3;

if (media >= 7) {
    console.log("Aluno aprovado!");
} else if (media >= 5 && media < 7) {
    console.log("Aluno em recuperação");
    console.log("Nota da recuperação: ", 14 - media);
} else {
    console.log("Aluno reprovado!");
}

console.log("Seu nome: ", nome);
console.log("Nota 1: ", nota1);
console.log("Nota 2: ", nota2);
console.log("Nota 3: ", nota3);

