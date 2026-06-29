package trabalho_eduarda; // Pacote da aplicação

// Classe Real que herda de Moeda
public class Real extends Moeda {

    // Construtor recebe a quantidade em Real e passa para a classe mãe
    public Real(double quantidade) {
        super(quantidade);
    }

    @Override
    public double converterParaReal() {
        // Real já está em Real, então não precisa converter
        return quantidade;
    }

    @Override
    public void detalhes() {
        // Exibe informação da moeda no formato Real
        System.out.println("Real: R$ " + quantidade);
    }
}
