/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package controller;

import java.awt.CardLayout;
import view.mainView;

/**
 *
 * @author wafah khonia
 */
public class mainController {

    private mainView view;
    private CardLayout cl;
    
    public mainController(mainView view) {
    this.view = view;
    initController();
    }

    private void initController() {

        view.getBtn_anggota().addActionListener(e -> showPanel("anggota"));
        view.getBtn_buku().addActionListener(e -> showPanel("buku"));
        view.getBtn_petugas().addActionListener(e -> showPanel("petugas"));
        view.getBtn_transaksi().addActionListener(e -> showPanel("transaksi"));

    }

    private void showPanel(String name) {
        CardLayout cl = (CardLayout) view.getMainPanel().getLayout();
        cl.show(view.getMainPanel(), name);
        view.getMainPanel().revalidate();
        view.getMainPanel().repaint();
    }
}