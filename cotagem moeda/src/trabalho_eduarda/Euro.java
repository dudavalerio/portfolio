package trabalho_eduarda; // Pacote da aplicação

// Classe Euro que herda de Moeda
public class Euro extends Moeda {

    // Taxa de conversão de Euro para Real
    private static final double TAXA = 6.32;

    // Construtor recebe a quantidade em Euro e envia para o construtor da classe mãe
    public Euro(double quantidade) {
        super(quantidade);
    }

    @Override
    public double converterParaReal() {
        // Converte o valor em Euro para Real
        return quantidade * TAXA;
    }

    @Override
    public void detalhes() {
        // Exibe informação no padrão visual de Euro
        System.out.println("Euro: € " + quantidade);
    }
}
