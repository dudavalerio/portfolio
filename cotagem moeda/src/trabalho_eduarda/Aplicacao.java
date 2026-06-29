package trabalho_eduarda; // Pacote da aplicação

import java.util.Scanner;

public class Aplicacao {

    public static void main(String[] args) {
        Scanner entrada = new Scanner(System.in); // Scanner para entrada do usuário
        Cofrinho cofre = new Cofrinho(); // Instância do cofrinho
        int opcao = -1; // Variável de controle do menu

        while (opcao != 0) { // Repete até o usuário escolher sair

            // Exibe o menu principal
            System.out.println("\n=== MENU DO COFRINHO ===");
            System.out.println("1 - Inserir moeda");
            System.out.println("2 - Excluir moeda");
            System.out.println("3 - Visualizar cofrinho");
            System.out.println("4 - Total em Reais");
            System.out.println("0 - Finalizar");

            opcao = lerInteiro(entrada, "Opção desejada: "); // Lê a opção com validação

            switch (opcao) {

                case 1: // Inserir moeda
                    System.out.println("\nTipo da moeda:");
                    System.out.println("1 - Real");
                    System.out.println("2 - Dólar");
                    System.out.println("3 - Euro");

                    int tipo = lerInteiro(entrada, "Escolha: "); // Lê o tipo de moeda
                    double qtd = lerDouble(entrada, "Quantidade: "); // Lê o valor da moeda

                    Moeda moeda = null; // Referência que receberá o tipo correto

                    // Instancia a moeda de acordo com o tipo lido
                    if (tipo == 1)
                        moeda = new Real(qtd);
                    else if (tipo == 2)
                        moeda = new Dolar(qtd);
                    else if (tipo == 3)
                        moeda = new Euro(qtd);
                    else {
                        System.out.println("Tipo inválido.");
                        break; // Sai do case
                    }

                    cofre.incluirMoeda(moeda); // Adiciona ao cofrinho
                    break;

                case 2: // Excluir moeda por índice
                    cofre.exibirConteudo(); // Exibe moedas antes de remover
                    int indice = lerInteiro(entrada, "Informe o índice para remover: ");
                    if (cofre.excluirPorIndice(indice))
                        System.out.println("Moeda excluída!");
                    else
                        System.out.println("Índice inexistente!");
                    break;

                case 3: // Listar conteúdo do cofrinho
                    cofre.exibirConteudo();
                    break;

                case 4: // Soma convertida para Real
                    double total = cofre.calcularTotal();
                    System.out.printf("Valor total em Reais: R$ %.2f%n", total);
                    break;

                case 0: // Encerrar programa
                    System.out.println("Fim...");
                    break;

                default:
                    System.out.println("Opção não reconhecida!"); // Entrada inválida
            }
        }

        entrada.close(); // Fecha o Scanner
    }


    // Lê um inteiro com validação — evita travamentos com letras
    private static int lerInteiro(Scanner sc, String mensagem) {
        while (true) {
            System.out.print(mensagem);
            if (sc.hasNextInt()) {
                int valor = sc.nextInt();
                return valor; // Retorna se for número válido
            } else {
                System.out.println("Entrada inválida! Digite apenas números inteiros.");
                sc.next(); // Descarta texto inválido
            }
        }
    }

    // Lê um double aceitando vírgula ou ponto — com tratamento de erro
    private static double lerDouble(Scanner sc, String mensagem) {
        while (true) {
            System.out.print(mensagem);
            String texto = sc.next().replace(",", "."); // Permite 10,5 e 10.5
            try {
                return Double.parseDouble(texto); // Converte quando válido
            } catch (NumberFormatException e) {
                System.out.println("Valor inválido! Use número (ex: 10, 10.5, 10,5).");
            }
        }
    }
}
