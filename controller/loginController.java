/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package controller;

import view.loginView;
import dao.petugasDAO;
import javax.swing.JOptionPane;
import model.petugas;
import view.mainView;

public class loginController {

    private loginView view;
    private petugasDAO dao;

    public loginController(loginView view) {

        this.view = view;
        dao = new petugasDAO();

    }

    public void login() {

        String username = view.getTextUsername().getText();

        String password = view.getTxtPassword().getText();

        if (username.isEmpty() || password.isEmpty()) {

            JOptionPane.showMessageDialog(
                    null,
                    "Username dan Password tidak boleh kosong!");

            return;
        }

        petugas p = dao.login(username, password);

        if (p != null) {

            JOptionPane.showMessageDialog(
                    null, "Login Berhasil! Selamat Datang " + p.getNama());

            new mainView().setVisible(true);
            view.dispose();

        } else {

            JOptionPane.showMessageDialog(
                    null,"Username dan Password Salah");

        }

    }
}