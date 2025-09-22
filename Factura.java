import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.Objects;

/**
 * Clase básica Factura para que compile la clase Cliente
 * Esta es una versión simplificada para el ejemplo
 */
public class Factura {
    
    public enum EstadoFactura {
        PENDIENTE("PENDIENTE"),
        PAGADA("PAGADA"),
        VENCIDA("VENCIDA"),
        CANCELADA("CANCELADA");
        
        private final String valor;
        
        EstadoFactura(String valor) {
            this.valor = valor;
        }
        
        public String getValor() {
            return valor;
        }
    }
    
    private Integer idFactura;
    private String numeroFactura;
    private LocalDate fechaFactura;
    private LocalDate fechaVencimiento;
    private double total;
    private EstadoFactura estado;
    
    public Factura() {
        this.estado = EstadoFactura.PENDIENTE;
    }
    
    public Factura(String numeroFactura, LocalDate fechaFactura, double total) {
        this();
        this.numeroFactura = numeroFactura;
        this.fechaFactura = fechaFactura;
        this.total = total;
    }
    
    // Getters y Setters
    public Integer getIdFactura() { return idFactura; }
    public void setIdFactura(Integer idFactura) { this.idFactura = idFactura; }
    
    public String getNumeroFactura() { return numeroFactura; }
    public void setNumeroFactura(String numeroFactura) { this.numeroFactura = numeroFactura; }
    
    public LocalDate getFechaFactura() { return fechaFactura; }
    public void setFechaFactura(LocalDate fechaFactura) { this.fechaFactura = fechaFactura; }
    
    public LocalDate getFechaVencimiento() { return fechaVencimiento; }
    public void setFechaVencimiento(LocalDate fechaVencimiento) { this.fechaVencimiento = fechaVencimiento; }
    
    public double getTotal() { return total; }
    public void setTotal(double total) { this.total = total; }
    
    public EstadoFactura getEstado() { return estado; }
    public void setEstado(EstadoFactura estado) { this.estado = estado; }
    
    public boolean estaVencida() {
        return fechaVencimiento != null && LocalDate.now().isAfter(fechaVencimiento) && estado == EstadoFactura.PENDIENTE;
    }
    
    @Override
    public String toString() {
        return String.format("Factura %s - $%.2f (%s)", numeroFactura, total, estado.getValor());
    }
    
    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (obj == null || getClass() != obj.getClass()) return false;
        Factura factura = (Factura) obj;
        return Objects.equals(numeroFactura, factura.numeroFactura);
    }
    
    @Override
    public int hashCode() {
        return Objects.hash(numeroFactura);
    }
}
