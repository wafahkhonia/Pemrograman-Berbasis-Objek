package controller;

import dao.bukuDAO;
import model.buku;
import view.bukuView;
import java.util.List;
import javax.swing.JOptionPane;
import javax.swing.table.DefaultTableModel;

public class bukuController {

    private bukuView view;
    private bukuDAO dao;
    private DefaultTableModel tablemodel;

    public bukuController(bukuView view) {

        this.view = view;
        dao = new bukuDAO();

        initTabelModel();
        tampilData();
        setTableClick();
        setButtonListener();

    }

    private void initTabelModel() {

        tablemodel = new DefaultTableModel(
                new Object[]{"ID Buku", "Judul", "Pengarang", "Penerbit", "Jumlah"},
                0
        );

        view.getTblBuku().setModel(tablemodel);
    }

    public void tampilData() {

        clearform();

        List<buku> list = dao.getAllBuku();

        DefaultTableModel model =
                (DefaultTableModel) view.getTblBuku().getModel();

        model.setRowCount(0);

        for (buku b : list) {

            Object[] row = {
                b.getId_buku(),
                b.getJudul(),
                b.getPengarang(),
                b.getPenerbit(),
                b.getJumlah()
            };

            model.addRow(row);
        }
    }

    public void setTableClick() {

        view.getTblBuku().getSelectionModel().addListSelectionListener(e -> {

            int row = view.getTblBuku().getSelectedRow();

            if (row != -1) {

                view.getTxt_idbuku().setText(
                        tablemodel.getValueAt(row, 0).toString());

                view.getTxtJudul().setText(
                        tablemodel.getValueAt(row, 1).toString());

                view.getTxtpengarang().setText(
                        tablemodel.getValueAt(row, 2).toString());

                view.getTxtpenerbit().setText(
                        tablemodel.getValueAt(row, 3).toString());

                view.getTxtjumlah().setText(
                        tablemodel.getValueAt(row, 4).toString());
            }

        });

    }

    public void clearform() {

        view.getTxt_idbuku().setText("");
        view.getTxtJudul().setText("");
        view.getTxtpengarang().setText("");
        view.getTxtpenerbit().setText("");
        view.getTxtjumlah().setText("");

    }

    public void simpanData() {
        buku b = new buku();
        b.setId_buku(
                Integer.parseInt(view.getTxt_idbuku().getText())
        );

        b.setJudul(view.getTxtJudul().getText());
        b.setPengarang(view.getTxtpengarang().getText());
        b.setPenerbit(view.getTxtpenerbit().getText());

        b.setJumlah(
                Integer.parseInt(view.getTxtjumlah().getText())
        );

        if (dao.insert(b)) {

            JOptionPane.showMessageDialog(view, "Data Tersimpan");

            tampilData();
            clearform();

        } else {

            JOptionPane.showMessageDialog(
                    view,
                    "Gagal Menyimpan Data"
            );

        }
    }

    public void updateData() {
        int baris = view.getTblBuku().getSelectedRow();

        if (baris != -1) {

            buku b = new buku();

            b.setId_buku(
                    Integer.parseInt(view.getTxt_idbuku().getText())
            );

            b.setJudul(view.getTxtJudul().getText());
            b.setPengarang(view.getTxtpengarang().getText());
            b.setPenerbit(view.getTxtpenerbit().getText());

            b.setJumlah(
                    Integer.parseInt(view.getTxtjumlah().getText())
            );

            if (dao.update(b)) {

                JOptionPane.showMessageDialog(
                        view,
                        "Data Terupdate"
                );

                tampilData();
                clearform();

            } else {

                JOptionPane.showMessageDialog(
                        view,
                        "Gagal Mengupdate Data"
                );

            }

        } else {

            JOptionPane.showMessageDialog(
                    view,
                    "Pilih baris data yang ingin diupdate"
            );

        }
    }

    
    public void hapusData() {

        int baris = view.getTblBuku().getSelectedRow();

        if (baris != -1) {

            int id = Integer.parseInt(
                view.getTblBuku()
                        .getValueAt(baris, 0)
                        .toString()
            );

        if (dao.delete(id)) {

            JOptionPane.showMessageDialog(
                    view,
                    "Baris Data dihapus"
            );

            tampilData();
            clearform();

        } else {

            JOptionPane.showMessageDialog(
                    view,
                    "Gagal Menghapus Data"
                );

            }

        } else {

        JOptionPane.showMessageDialog(
                view,
                "Pilih baris data yang ingin dihapus"
        );

    }
}


    }

    public void setButtonListener() {

        view.getBtnSimpan().addActionListener(
                e -> simpanData()
        );

        view.getBtnHapus().addActionListener(
                e -> hapusData()
        );

        view.getBtnUbah().addActionListener(
                e -> updateData()
        );

        view.getBtnRefresh().addActionListener(
                e -> tampilData()
        );
    }
