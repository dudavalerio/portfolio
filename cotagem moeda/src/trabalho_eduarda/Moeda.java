package trabalho_eduarda; // Pacote da aplicação

// Classe abstrata base para diferentes tipos de moedas
public abstract class Moeda {
    
    // Quantidade da moeda armazenada (valor em Real, Dólar, Euro.)
    protected double quantidade;

    // Construtor que recebe a quantidade e armazena no atributo
    public Moeda(double quantidade) {
        this.quantidade = quantidade;
    }

    // Cada moeda deve implementar sua forma de conversão para Real
    public abstract double converterParaReal();

    // Cada moeda define como exibe seus detalhes
    public abstract void detalhes();
}
