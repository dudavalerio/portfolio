package trabalho_eduarda; // Pacote da aplicação

import java.util.ArrayList; // Estrutura para armazenar as moedas

public class Cofrinho {

    // Lista que guarda objetos do tipo Moeda
    private ArrayList<Moeda> moedas = new ArrayList<>();

    // Adiciona uma moeda ao cofrinho
    public void incluirMoeda(Moeda m) {
        moedas.add(m);
        System.out.println("Moeda armazenada!");
    }

    // Remove uma moeda pelo índice informado
    public boolean excluirPorIndice(int posicao) {
        // Verifica se o índice é válido antes de remover
        if (posicao < 0 || posicao >= moedas.size()) {
            return false; // Não remove se estiver fora do intervalo
        }
        moedas.remove(posicao);
        return true;
    }

    // Exibe todas as moedas armazenadas
    public void exibirConteudo() {
        // Caso o cofrinho esteja vazio
        if (moedas.isEmpty()) {
            System.out.println("Nenhuma moeda cadastrada.");
            return;
        }

        System.out.println("\n--- Conteúdo do Cofrinho ---");
        // Mostra posição da moeda e seus detalhes
        for (int i = 0; i < moedas.size(); i++) {
            System.out.print(i + " -> ");
            moedas.get(i).detalhes(); // Método exibido conforme o tipo da moeda
        }
    }

    // Calcula o valor total convertido para Real
    public double calcularTotal() {
        double soma = 0;
        // Soma cada moeda já convertida para Real
        for (Moeda m : moedas) {
            soma += m.converterParaReal();
        }
        return soma;
    }
}
