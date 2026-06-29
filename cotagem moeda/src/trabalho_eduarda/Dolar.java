package trabalho_eduarda; // Pacote da aplicação

// Classe Dolar que herda da classe Moeda
public class Dolar extends Moeda {

    // Taxa de conversão de Dólar para Real
    private static final double TAXA = 5.43;

    // Construtor recebe a quantidade em Dólar e passa para a classe mãe
    public Dolar(double quantidade) {
        super(quantidade);
    }

    @Override
    public double converterParaReal() {
        // Converte o valor para Real usando a taxa
        return quantidade * TAXA;
    }

    @Override
    public void detalhes() {
        // Exibe informação da moeda
        System.out.println("Dólar: US$ " + quantidade);
    }
}
