package task1;

public interface Scenario {
    void run(Bank bank, int threads, int transfers) throws Exception;
}
